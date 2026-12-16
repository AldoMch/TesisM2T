"""Casos de aceptación locales; sin servicios externos ni credenciales."""
import copy
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fase4_m2t import generate_plantuml
from fase5.reporte_validacion import (ProjectPaths, preparar_reporte_proyecto, crear_reporte_json,
    crear_reporte_markdown, crear_renderizador, extraer_metricas_modelo, ejecutar_fase5, renderizar_diagramas_validos)
from fase5.motor_plantuml import PlantUmlEngine
from fase5.verificacion_m2t import comparar_proyeccion, analizar_plantuml_generado, leer_requisitos, comprobar_conservacion_requisitos
from datetime import datetime


def model():
    return {'requirements': [{'id': 'R1', 'description': 'Texto'}],
            'components': [{'id': 'A', 'name': 'Uno', 'tracesTo': ['R1']},
                           {'id': 'B', 'name': 'Dos', 'tracesTo': []}],
            'connectors': [{'source': 'A', 'target': 'B', 'type': 'usa'}]}

PUML = '@startuml\ncomponent "Uno" as A\ncomponent "Dos" as B\nA --> B : usa\n@enduml\n'


class FidelityTests(unittest.TestCase):
    def compare(self, text=PUML, candidate=None):
        return comparar_proyeccion(candidate or model(), analizar_plantuml_generado(text))

    def test_equivalent(self):
        self.assertEqual(self.compare()['status'], 'passed')

    def test_name_changed_same_count(self):
        self.assertTrue(self.compare(PUML.replace('Uno', 'Otro'))['component_name_mismatches'])

    def test_inverted_same_count(self):
        self.assertTrue(self.compare(PUML.replace('A --> B', 'B --> A'))['missing_connectors'])

    def test_label_changed(self):
        self.assertTrue(self.compare(PUML.replace(': usa', ': escribe'))['unexpected_connectors'])

    def test_substitution_same_count(self):
        self.assertTrue(self.compare(PUML.replace('A --> B', 'A --> A'))['missing_connectors'])

    def test_missing_component(self):
        self.assertTrue(self.compare(PUML.replace('component "Dos" as B\n', ''))['missing_components'])

    def test_extra_component(self):
        self.assertTrue(self.compare(PUML.replace('@enduml', 'component "Extra" as C\n@enduml'))['unexpected_components'])

    def test_duplicate_alias(self):
        self.assertTrue(self.compare(PUML.replace('as B', 'as A'))['parse_errors'])

    def test_collisions_resolved_by_sorted_id(self):
        m = model()
        m['components'][0]['id'] = 'A-B'
        m['components'][1]['id'] = 'AB'
        m['connectors'][0].update(source='A-B', target='AB')
        text = '@startuml\ncomponent "Uno" as AB\ncomponent "Dos" as AB_1\nAB --> AB_1 : usa\n@enduml\n'
        result = self.compare(text, m)
        self.assertEqual(result['status'], 'passed')
        self.assertTrue(result['alias_collisions'])
        self.assertEqual(self.compare(text.replace('AB_1', 'AB'), m)['status'], 'failed')

    def test_missing_endpoint(self):
        self.assertTrue(self.compare(PUML.replace('A --> B', 'A --> X'))['parse_errors'])

    def test_introduced_duplicate(self):
        result = self.compare(PUML.replace('@enduml', 'A --> B : usa\n@enduml'))
        self.assertEqual(result['unexpected_connectors'][0]['count'], 1)
        self.assertFalse(result['model_duplicate_connectors'])

    def test_duplicates_in_model_preserved(self):
        m = model()
        m['connectors'] *= 2
        result = self.compare(PUML.replace('@enduml', 'A --> B : usa\n@enduml'), m)
        self.assertEqual(result['status'], 'passed')
        self.assertEqual(result['model_duplicate_connectors'][0]['count'], 2)

    def test_parallel_labels(self):
        m = model()
        m['connectors'].append({'source': 'A', 'target': 'B', 'type': 'escribe'})
        self.assertEqual(self.compare(PUML.replace('@enduml', 'A --> B : escribe\n@enduml'), m)['status'], 'passed')

    def test_unicode_quotes_backslashes_and_newlines(self):
        m = model()
        m['components'][0].update(id='Á-中', name='Niño "中" \\n literal\nfin\rtexto')
        m['connectors'][0].update(source='Á-中', type='"lee" \\ruta\nfin')
        # La prueba de integración del emisor se contrasta con una expectativa literal independiente.
        text = '@startuml\ncomponent "Dos" as B\ncomponent "Niño \\"中\\" \\\\n literal fin texto" as Á中\nÁ中 --> B : \\"lee\\" \\\\ruta fin\n@enduml\n'
        self.assertEqual(self.compare(text, m)['status'], 'passed')
        self.assertEqual(generate_plantuml(m), text)

    def test_reordered(self):
        lines = PUML.splitlines()
        text = '\n'.join([lines[0], lines[3], lines[2], lines[1], lines[4]])
        self.assertEqual(self.compare(text)['status'], 'passed')

    def test_directives_and_outside_subset(self):
        for text in [PUML.replace('@startuml', '@startuml bad'), PUML.replace('@enduml', ''),
                     PUML.replace('component "Uno" as A', 'rectangle "Uno" as A'),
                     PUML.replace('"Uno"', '"sin cierre'), PUML.replace('"Uno"', '"malo\\q"')]:
            with self.subTest(text=text):
                self.assertTrue(analizar_plantuml_generado(text).errors)

    def test_label_priority_and_fallback(self):
        for fields, label in [({'type': ' ', 'protocol': ' http '}, ' http '), ({}, 'relates_to')]:
            m = model()
            m['connectors'] = [dict(source='A', target='B', **fields)]
            self.assertEqual(self.compare(PUML.replace(': usa', ': ' + label), m)['status'], 'passed')


class EngineTests(unittest.TestCase):
    def engine(self, render_action, help_text='-checkonly'):
        def runner(command, **kwargs):
            if '-version' in command:
                return subprocess.CompletedProcess(command, 0, 'PlantUML test-version', '')
            if '-help' in command:
                return subprocess.CompletedProcess(command, 0, help_text, '')
            if '-checkonly' in command:
                return subprocess.CompletedProcess(command, 0, '', '')
            return render_action(command)
        return PlantUmlEngine(['fake-plantuml'], runner=runner)

    def test_unavailable(self):
        renderer = crear_renderizador({}, which=lambda _: None)
        self.assertEqual(renderer.state, 'unavailable')

    def test_syntax_error(self):
        result = self.engine(lambda cmd: subprocess.CompletedProcess(cmd, 200, '', 'Syntax Error?')).verificar_diagrama(PUML)
        self.assertEqual(result['render']['cause'], 'syntax')
        self.assertEqual(result['syntax']['status'], 'passed')

    def test_timeout(self):
        def fail(cmd):
            raise subprocess.TimeoutExpired(cmd, 120, output=b'partial', stderr=b'wait')
        result = self.engine(fail).verificar_diagrama(PUML)['render']
        self.assertTrue(result['timed_out'])
        self.assertEqual(result['stdout'], 'partial')

    def test_environment(self):
        result = self.engine(lambda cmd: subprocess.CompletedProcess(cmd, 1, '', 'Graphviz not found')).verificar_diagrama(PUML)
        self.assertEqual(result['render']['cause'], 'missing_dependency')

    def test_permissions(self):
        def fail(cmd):
            raise PermissionError('permission denied')
        self.assertEqual(self.engine(fail).verificar_diagrama(PUML)['render']['cause'], 'permissions')

    def test_old_svg_is_not_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            old = Path(directory) / 'candidate.svg'
            old.write_text('<svg>old</svg>')
            result = self.engine(lambda cmd: subprocess.CompletedProcess(cmd, 0, '', '')).verificar_diagrama(PUML)
            self.assertEqual(result['render']['status'], 'failed')
            self.assertEqual(old.read_text(), '<svg>old</svg>')

    def test_success_without_artifact(self):
        self.assertEqual(self.engine(lambda cmd: subprocess.CompletedProcess(cmd, 0, '', '')).verificar_diagrama(PUML)['render']['cause'], 'missing_artifact')

    def test_current_artifact_persisted(self):
        def render(cmd):
            Path(cmd[-1]).with_suffix('.svg').write_text('<svg>current</svg>')
            return subprocess.CompletedProcess(cmd, 0, '', '')
        with tempfile.TemporaryDirectory() as directory:
            engine = self.engine(render)
            engine.evidence_root = Path(directory)
            result = engine.verificar_diagrama(PUML, nombre_proyecto='JAVA/Smart Recipe')
            evidence = result['render']
            self.assertEqual(evidence['status'], 'passed')
            self.assertEqual(Path(evidence['artifact']).read_text(), '<svg>current</svg>')
            self.assertRegex(Path(evidence['artifact']).name,
                             r'^JAVA_Smart_Recipe_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}_\d{6}\.svg$')
            self.assertEqual(result['version']['stdout'], 'PlantUML test-version')
            self.assertIn('duration_seconds', evidence)
            self.assertFalse(Path(evidence['command'][-1]).exists())

    def test_help_descriptions_are_not_process_errors(self):
        engine = self.engine(lambda cmd: subprocess.CompletedProcess(cmd, 1, '', 'failure'),
                             help_text='-graphvizdot Path to Graphviz\n-checkonly To check syntax errors')
        self.assertEqual(engine.help['status'], 'passed')
        self.assertEqual(engine.verificar_diagrama(PUML)['syntax']['status'], 'passed')

    def test_no_syntax_flag_without_capability(self):
        result = self.engine(lambda cmd: subprocess.CompletedProcess(cmd, 1, '', 'failure'), help_text='other options').verificar_diagrama(PUML)
        self.assertEqual(result['syntax']['status'], 'not_run')
        self.assertEqual(result['render']['cause'], 'undetermined')

    def test_error_svg_despite_zero_exit(self):
        def render(cmd):
            Path(cmd[-1]).with_suffix('.svg').write_text('<svg>Syntax Error</svg>')
            return subprocess.CompletedProcess(cmd, 0, '', '')
        self.assertEqual(self.engine(render).verificar_diagrama(PUML)['render']['status'], 'failed')


class RequirementStateTests(unittest.TestCase):
    def test_substituted_requirement_same_count(self):
        prepared = [{'id': 'X', 'description': 'Texto'}]
        evidence = comprobar_conservacion_requisitos(prepared, model())
        self.assertEqual(evidence['missing_requirements'], ['X'])
        self.assertEqual(evidence['unexpected_requirements'], ['R1'])

    def test_unicode_line_separator_is_content(self):
        text = json.dumps({'req_id': 'R', 'requirement': 'A\u2028B'}, ensure_ascii=False)
        self.assertEqual(leer_requisitos(text)[0]['description'], 'A\u2028B')

    def test_modified_text(self):
        evidence = comprobar_conservacion_requisitos([{'id': 'R1', 'description': 'Otro'}], model())
        self.assertTrue(evidence['modified_requirements'])

    def test_zero_denominator_undefined(self):
        m = model()
        m['requirements'] = []
        self.assertIsNone(comprobar_conservacion_requisitos([], m)['declared_coverage']['percent'])
        self.assertIsNone(extraer_metricas_modelo(m).porcentaje_cobertura)

    def test_format_must_be_valid_not_line_count(self):
        for text in ['{}\n', '\n', '{bad}', '{"req_id":"R","requirement":"X"}\n{}']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                leer_requisitos(text)

    def setup_project(self, root):
        dataset, output = root / 'dataset/JAVA/Test', root / 'output/JAVA/Test'
        (dataset / 'AD').mkdir(parents=True)
        output.mkdir(parents=True)
        (dataset / 'req_final.jsonl').write_text('{"req_id":"R1","requirement":"Texto"}\n')
        (dataset / 'AD/ad.puml').write_text(PUML)
        (output / '3_modelo_validado.json').write_text(json.dumps(model()))
        (output / '4_codigo_final.puml').write_text(PUML)
        return ProjectPaths('JAVA', 'Test', dataset, output)

    def test_reference_failure_independent(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = self.setup_project(Path(directory))
            paths.ruta_referencia.unlink()
            report = preparar_reporte_proyecto(paths)
            self.assertEqual(report.dimensions['reference']['status'], 'unavailable')
            self.assertEqual(report.fidelity['status'], 'passed')
            self.assertEqual(report.dimensions['prior']['status'], 'passed')

    def test_rejection_not_accepted_and_provenance_ambiguous(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = self.setup_project(Path(directory))
            paths.ruta_error_fase3.write_text('{"detalles":["rechazo"]}')
            report = preparar_reporte_proyecto(paths)
            self.assertIsNone(report.model)
            self.assertEqual(report.dimensions['fidelity']['status'], 'not_run')
            self.assertTrue(report.provenance.startswith('ambiguous'))
            self.assertEqual(crear_reporte_json([report], '')['eligible_projects'], 0)

    def test_reports_do_not_modify_sources_and_l1_not_run(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = self.setup_project(root)
            files = [p for p in root.rglob('*') if p.is_file()]
            before = {p: p.read_bytes() for p in files}
            report_path = root / 'report.md'
            self.assertEqual(ejecutar_fase5(['--dataset', str(root/'dataset'), '--salidas', str(root/'output'),
                                   '--reporte', str(report_path), '--sin-render']), 0)
            result = json.loads(report_path.with_suffix('.json').read_text())
            self.assertEqual(result['projects'][0]['dimensions']['l1']['status'], 'not_run')
            self.assertEqual(result['projects'][0]['dimensions']['render']['status'], 'not_run')
            self.assertEqual(before, {p: p.read_bytes() for p in files})
            self.assertEqual(len(result['projects'][0]['hashes']), 4)
            self.assertEqual(result['descriptive_statistics']['components']['n'], 1)

    def test_strict_and_default_exit_codes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = self.setup_project(root)
            paths.ruta_plantuml.write_text(PUML.replace('A --> B', 'B --> A'))
            args = ['--dataset', str(root/'dataset'), '--salidas', str(root/'output'),
                    '--reporte', str(root/'report.md'), '--sin-render']
            self.assertEqual(ejecutar_fase5(args), 0)
            self.assertEqual(ejecutar_fase5(args + ['--estricto']), 1)
            self.assertEqual(ejecutar_fase5(['--dataset', str(root/'absent'), '--sin-render']), 2)

    def test_block_report_overwriting_source_or_benchmark(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = self.setup_project(root)
            for target in [paths.ruta_modelo, paths.dataset_dir/'report.md']:
                self.assertEqual(ejecutar_fase5(['--dataset', str(root/'dataset'), '--salidas', str(root/'output'),
                                       '--reporte', str(target), '--sin-render']), 2)


class BenchmarkAdapterTests(unittest.TestCase):
    REFERENCE = ('@startuml\npackage Business {\ncomponent "Uno" as A\n}\n'
                 'package Data {\ncomponent "Dos" as B\n}\nBusiness --> Data\n@enduml\n')

    def alignment(self, srs):
        from R2ABench.evaluation_script.l1_structural import _alignment_fingerprint
        from R2ABench.evaluation_script.plantuml_parser import PlantUMLParser
        parser = PlantUMLParser()
        gt, pred = parser.parse(self.REFERENCE), parser.parse(PUML)
        predicted_by_name = {node.rsplit('::', 1)[-1]: node for node in pred.entity_nodes}
        pairs = [(node, predicted_by_name[node.rsplit('::', 1)[-1]]) for node in gt.entity_nodes]
        return {
            'matched_pairs': [{'gt_nodes': [r], 'predicted_nodes': [p], 'is_boundary_correct': True} for r, p in pairs],
            'reference_node_coverage': [{'gt_node': r, 'covered': True, 'covering_predicted_nodes': [p]} for r, p in pairs],
            'predicted_node_grounding': [{'predicted_node': p, 'grounded': True, 'reference_nodes': [r]} for r, p in pairs],
            '_provenance': {'fingerprint': _alignment_fingerprint(srs, gt, pred)},
        }

    def test_missing_configuration(self):
        from fase5.benchmark_adapter import evaluar_l1_jerarquico, evaluar_l2_semantico
        with patch('urllib.request.urlopen', side_effect=AssertionError('Red prohibida')):
            self.assertEqual(evaluar_l1_jerarquico(PUML, self.REFERENCE, 'SRS')['status'], 'not_run')
            self.assertEqual(evaluar_l2_semantico(PUML, 'SRS', None)['status'], 'not_run')

    def test_hierarchy_counts_container_edges_and_rejects_stale_cache(self):
        from fase5.benchmark_adapter import evaluar_l1_jerarquico
        with tempfile.TemporaryDirectory() as directory, patch('urllib.request.urlopen', side_effect=AssertionError('Red prohibida')):
            cache = Path(directory) / 'alignment.json'
            cache.write_text(json.dumps(self.alignment('SRS')), encoding='utf-8')
            result = evaluar_l1_jerarquico(PUML, self.REFERENCE, 'SRS', cache)
            self.assertEqual(result['status'], 'passed')
            self.assertEqual(result['metric_variant'], 'l1-hierarchy-offline-v1')
            self.assertEqual(result['metrics']['l1_reference_included_container_edge_count'], 1)
            self.assertEqual(result['metrics']['l1_edge_f1'], 1)
            self.assertEqual(result['alignment_source'], 'cache')
            self.assertEqual(evaluar_l1_jerarquico(PUML, self.REFERENCE, 'Otro SRS', cache)['status'], 'not_run')

    def test_benchmark_cli_writes_both_levels_and_reuses_evidence(self):
        import csv
        from R2ABench.evaluation_script.l2_semantic import L2_DIMENSIONS
        scores = {'scores': {d: {'score': 4, 'reasoning': 'Puntaje sintético de prueba.'} for d in L2_DIMENSIONS}}
        reqcov = {'requirement_assessments': [{
            'req_id': 'R1', 'main_responsibility': 'Gestionar Texto', 'covered': 1,
            'evidence': ['component "Uno" as A'], 'reason': 'Caso sintético para validar el formato.',
        }]}
        with tempfile.TemporaryDirectory() as directory, patch.dict('os.environ', {
            'OPENAI_MODEL': 'mock-judge', 'OPENAI_BASE_URL': 'https://mock.invalid/v1', 'OPENAI_API_KEY': 'test-key',
        }), patch('urllib.request.urlopen', side_effect=AssertionError('Red prohibida')):
            root = Path(directory)
            paths = RequirementStateTests().setup_project(root)
            paths.ruta_referencia.write_text(self.REFERENCE, encoding='utf-8')
            (paths.dataset_dir / 'checked_srs.md').write_text('SRS', encoding='utf-8')
            args = ['--dataset', str(root/'dataset'), '--salidas', str(root/'output'), '--sin-render',
                    '--proyecto', 'JAVA/Test', '--reporte', str(root/'pilot.md'), '--juez-l1', '--juez-l2']
            with patch('R2ABench.evaluation_script.l1_structural._call_alignment_judge',
                       return_value=self.alignment('SRS')) as l1, patch(
                       'R2ABench.evaluation_script.l2_semantic._chat_completion',
                       side_effect=[json.dumps(scores), json.dumps(reqcov)]) as l2:
                self.assertEqual(ejecutar_fase5(args), 0)
                l1.assert_called_once()
                self.assertEqual(l2.call_count, 2)
                self.assertIn(PUML, l2.call_args_list[0].args[0])
                l1.reset_mock()
                l2.reset_mock()
                self.assertEqual(ejecutar_fase5(args), 0)
                l1.assert_not_called()
                l2.assert_not_called()
                # Invalida solo L2 cambiando el texto de requisitos. Un fallo de ReqCov
                # conserva las cinco puntuaciones holísticas y queda marcado como parcial.
                paths.ruta_requisitos.write_text('{"req_id":"R1","requirement":"Cambió Texto"}\n', encoding='utf-8')
                l2.side_effect = [json.dumps(scores), '{}']
                self.assertEqual(ejecutar_fase5(args), 0)
                l1.assert_not_called()
                self.assertEqual(l2.call_count, 2)
            with (root/'pilot_BENCHMARK.csv').open(newline='', encoding='utf-8') as stream:
                row, = list(csv.DictReader(stream))
            self.assertEqual(row['l1_edge_f1'], '1.0')
            self.assertEqual(row['l2_status'], 'partial')
            self.assertEqual(row['l2_completeness_score'], '4')
            self.assertEqual(row['l2_requirement_coverage_percent'], '')
            levels = json.loads((root/'pilot.json').read_text(encoding='utf-8'))['projects'][0]['dimensions']
            self.assertEqual(levels['l1']['alignment_source'], 'cache')
            self.assertEqual(levels['l2']['source'], 'judge')
            self.assertNotIn('test-key', (root/'pilot.json').read_text(encoding='utf-8'))

    def test_l1_retries_temporary_failure(self):
        from fase5.benchmark_adapter import JudgeSettings, evaluar_l1_jerarquico
        from R2ABench.evaluation_script.l1_structural import L1AlignmentError
        with tempfile.TemporaryDirectory() as directory, patch('fase5.benchmark_adapter.time.sleep') as sleep, patch(
            'R2ABench.evaluation_script.l1_structural._call_alignment_judge',
            side_effect=[L1AlignmentError('alignment judge request failed: HTTP 503'), self.alignment('SRS')],
        ) as judge:
            result = evaluar_l1_jerarquico(PUML, self.REFERENCE, 'SRS',
                judge=JudgeSettings('mock', 'https://mock.invalid', 'key'), evidence_root=Path(directory))
            self.assertEqual(result['status'], 'passed')
            self.assertEqual(judge.call_count, 2)
            sleep.assert_called_once_with(5)

    def test_quota_failure_stops_following_calls_but_allows_cached_alignment(self):
        from fase5.benchmark_adapter import JudgeSettings, evaluar_l1_jerarquico, evaluar_l2_semantico
        from R2ABench.evaluation_script.l1_structural import L1AlignmentError
        with tempfile.TemporaryDirectory() as directory, patch('fase5.benchmark_adapter.time.sleep') as sleep, patch(
            'R2ABench.evaluation_script.l1_structural._call_alignment_judge',
            side_effect=L1AlignmentError('alignment judge request failed: HTTP 429'),
        ) as request, patch('urllib.request.urlopen', side_effect=AssertionError('Red prohibida')):
            root = Path(directory)
            judge = JudgeSettings('mock', 'https://mock.invalid', 'key')
            self.assertEqual(evaluar_l1_jerarquico(PUML, self.REFERENCE, 'SRS',
                judge=judge, evidence_root=root)['status'], 'failed')
            self.assertEqual(evaluar_l2_semantico(PUML, 'SRS', None,
                judge=judge, evidence_root=root)['status'], 'not_run')
            self.assertEqual(evaluar_l1_jerarquico(PUML, self.REFERENCE, 'SRS',
                judge=judge, evidence_root=root)['status'], 'not_run')
            request.assert_called_once()
            sleep.assert_not_called()
            cache = root / 'alignment.json'
            cache.write_text(json.dumps(self.alignment('SRS')), encoding='utf-8')
            self.assertEqual(evaluar_l1_jerarquico(PUML, self.REFERENCE, 'SRS', cache,
                judge=judge, evidence_root=root)['status'], 'passed')

    def test_l2_retry_is_bounded_and_preserves_partial_scores(self):
        from fase5.benchmark_adapter import ControlConsultas
        from unittest.mock import Mock
        failed = {'l2_error': 'judge request failed: 503 overload',
                  'l2_requirement_coverage_error': 'judge request failed: 503 overload'}
        with patch('fase5.benchmark_adapter.time.sleep') as sleep:
            request = Mock(return_value=failed)
            self.assertEqual(ControlConsultas().ejecutar_consulta(request), failed)
            self.assertEqual(request.call_count, 3)
            self.assertEqual([call.args[0] for call in sleep.call_args_list], [5, 10])
            request.reset_mock()
            sleep.reset_mock()
            partial = dict(failed, l2_error=None, l2_completeness_score=4)
            request.return_value = partial
            self.assertEqual(ControlConsultas().ejecutar_consulta(request), partial)
            request.assert_called_once()
            sleep.assert_not_called()

    def test_console_reports_failed_evaluations_and_disabled_renderer(self):
        import io
        from contextlib import redirect_stdout
        with tempfile.TemporaryDirectory() as directory, patch.dict('os.environ', {
            'OPENAI_MODEL': 'mock', 'OPENAI_BASE_URL': 'https://mock.invalid', 'OPENAI_API_KEY': 'key',
        }), patch('fase5.reporte_validacion.evaluar_l1_jerarquico', return_value={
            'status': 'failed', 'reason': 'HTTP 503',
        }), patch('fase5.reporte_validacion.evaluar_l2_semantico', return_value={
            'status': 'failed', 'metrics': {'l2_error': 'HTTP 503'},
        }):
            root = Path(directory)
            paths = RequirementStateTests().setup_project(root)
            (paths.dataset_dir / 'checked_srs.md').write_text('SRS', encoding='utf-8')
            output = io.StringIO()
            with redirect_stdout(output):
                result = ejecutar_fase5(['--dataset', str(root/'dataset'), '--salidas', str(root/'output'),
                    '--reporte', str(root/'report.md'), '--sin-render', '--juez-l1', '--juez-l2'])
            self.assertEqual(result, 0)
            self.assertIn('L1=failed; L2=failed', output.getvalue())
            self.assertIn('Renderizador: deshabilitado mediante --sin-render', output.getvalue())

    def test_l2_only_runs_even_when_reference_is_missing(self):
        from fase5.benchmark_adapter import JudgeSettings
        with tempfile.TemporaryDirectory() as directory, patch('fase5.reporte_validacion.evaluar_l2_semantico') as l2:
            paths = RequirementStateTests().setup_project(Path(directory))
            paths.ruta_referencia.unlink()
            (paths.dataset_dir / 'checked_srs.md').write_text('SRS', encoding='utf-8')
            l2.return_value = {'status': 'passed'}
            report = preparar_reporte_proyecto(paths, l2_judge=JudgeSettings('mock', 'https://mock.invalid', 'key'),
                                          evidence_root=Path(directory))
            l2.assert_called_once()
            self.assertEqual(report.dimensions['l1']['status'], 'not_run')
            self.assertEqual(report.dimensions['l2']['status'], 'passed')


class RealIntegrationTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('plantuml'), 'PlantUML no instalado; no se descarga ni instala.')
    def test_real_engine(self):
        engine = PlantUmlEngine([shutil.which('plantuml')])
        self.assertEqual(engine.verificar_diagrama(PUML)['render']['status'], 'passed')


if __name__ == '__main__':
    unittest.main()
