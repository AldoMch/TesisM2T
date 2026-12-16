"""Verifica el transporte CLI sin consultar modelos ni servicios externos."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fase5.benchmark_adapter import evaluar_l1_jerarquico, evaluar_l2_semantico
from fase5.juez_codex import ClienteCodex, crear_juez_codex, esquema_respuesta


PUML = '@startuml\ncomponent "Uno" as A\ncomponent "Dos" as B\nA --> B : usa\n@enduml\n'
REQUISITOS = '{"req_id":"R1","requirement":"Texto"}\n'


def respuesta_sintetica(payload):
    """Devuelve juicios de prueba con el formato que solicitan los evaluadores."""
    prompt = payload['messages'][0]['content']
    if payload['response_format']['type'] == 'json_schema':
        resultado = {
            'matched_pairs': [{'gt_node': f'r{i}', 'predicted_nodes': [f'p{i}'],
                               'is_boundary_correct': True} for i in (1, 2)],
            'reference_node_coverage': [{'gt_node': f'r{i}', 'covered': True,
                                         'covering_predicted_nodes': [f'p{i}']} for i in (1, 2)],
            'predicted_node_grounding': [{'predicted_node': f'p{i}', 'grounded': True,
                                          'reference_nodes': [f'r{i}']} for i in (1, 2)],
        }
    elif '<REQ_FINAL_JSONL>' in prompt:
        resultado = {'requirement_assessments': [{
            'req_id': 'R1', 'main_responsibility': 'Texto', 'covered': 1,
            'evidence': ['component "Uno" as A'], 'reason': 'Evidencia sintética.'}]}
    else:
        resultado = {'scores': {d: {'score': 4, 'reasoning': 'Puntaje sintético.'} for d in
                     ('completeness', 'faithfulness', 'architectural_rationality', 'traceability', 'readability')},
                     'metrics': {'asr_coverage': 0.5, 'unsupported_inference_rate': 0.1}}
    return json.dumps(resultado)


class PruebasClienteCodex(unittest.TestCase):
    def test_consulta_aislada_y_entorno_sin_claves_api(self):
        def ejecutar(comando, **opciones):
            self.assertNotIn('OPENAI_API_KEY', opciones['env'])
            self.assertNotIn('CODEX_API_KEY', opciones['env'])
            self.assertNotIn('OPENAI_BASE_URL', opciones['env'])
            if 'login' in comando:
                return subprocess.CompletedProcess(comando, 0, 'Logged in using ChatGPT', '')
            self.assertEqual(comando[1], 'exec')
            self.assertIn('--ignore-user-config', comando)
            self.assertIn('forced_login_method="chatgpt"', comando)
            self.assertIn('read-only', comando)
            self.assertEqual(comando[comando.index('-m') + 1], 'gpt-6.2-sol')
            self.assertIn('model_reasoning_effort="medium"', comando)
            self.assertNotEqual(Path(opciones['cwd']), Path.cwd())
            self.assertIn('consulta sintética', opciones['input'])
            destino = Path(comando[comando.index('--output-last-message') + 1])
            destino.write_text('{"ok":true}', encoding='utf-8')
            return subprocess.CompletedProcess(comando, 0, '', '')

        with patch.dict('os.environ', {'OPENAI_API_KEY': 'no-usar', 'CODEX_API_KEY': 'no-usar',
                                      'OPENAI_BASE_URL': 'https://no-usar.invalid'}), patch(
                'fase5.juez_codex.subprocess.run', side_effect=ejecutar) as proceso:
            cliente = ClienteCodex('/codex-prueba', 'gpt-6.2-sol', 'medium')
            cliente.comprobar_sesion()
            self.assertEqual(json.loads(cliente.consultar({'model': cliente.modelo,
                'messages': [{'role': 'user', 'content': 'consulta sintética'}]})), {'ok': True})
            self.assertEqual(proceso.call_count, 2)

    def test_sesion_api_rechazada(self):
        with patch('fase5.juez_codex.subprocess.run', return_value=subprocess.CompletedProcess([], 0, 'Logged in using API key', '')):
            with self.assertRaisesRegex(ValueError, 'sesión de ChatGPT'):
                ClienteCodex('/codex-prueba', 'modelo', 'medium').comprobar_sesion()

    def test_limite_suspende_consultas_sin_reintentar_cli(self):
        with patch('fase5.juez_codex.subprocess.run', return_value=subprocess.CompletedProcess([], 1, '', 'You have hit your usage limit')) as proceso:
            cliente = ClienteCodex('/codex-prueba', 'modelo', 'medium')
            payload = {'model': 'modelo', 'messages': [{'role': 'user', 'content': 'evaluar'}]}
            for _ in range(2):
                with self.assertRaisesRegex(RuntimeError, '429'):
                    cliente.consultar(payload)
            proceso.assert_called_once()

    def test_timeout_no_es_puntaje(self):
        with patch('fase5.juez_codex.subprocess.run', side_effect=subprocess.TimeoutExpired('codex', 480)):
            with self.assertRaisesRegex(RuntimeError, '480 segundos'):
                ClienteCodex('/codex-prueba', 'modelo', 'medium').consultar({
                    'model': 'modelo', 'messages': [{'role': 'user', 'content': 'evaluar'}]})

    def test_esquema_l1_no_se_modifica(self):
        esquema = {'type': 'object', 'properties': {}}
        self.assertIs(esquema_respuesta({'response_format': {'type': 'json_schema',
                     'json_schema': {'schema': esquema}}}), esquema)


class PruebasIntegracionCodex(unittest.TestCase):
    def test_comando_fase5_con_codex_sin_configurar_api(self):
        from fase5.reporte_validacion import ejecutar_fase5
        with tempfile.TemporaryDirectory() as carpeta, patch.dict('os.environ', {}, clear=True), patch(
                'fase5.juez_codex.ClienteCodex.comprobar_sesion'), patch(
                'fase5.juez_codex.ClienteCodex.consultar', side_effect=respuesta_sintetica) as consulta:
            raiz = Path(carpeta)
            entrada = raiz / 'dataset' / 'JAVA' / 'Prueba'
            salida = raiz / 'salidas' / 'JAVA' / 'Prueba'
            (entrada / 'AD').mkdir(parents=True)
            salida.mkdir(parents=True)
            (entrada / 'req_final.jsonl').write_text(REQUISITOS, encoding='utf-8')
            (entrada / 'checked_srs.md').write_text('SRS', encoding='utf-8')
            (entrada / 'AD' / 'ad.puml').write_text(PUML, encoding='utf-8')
            modelo = {'requirements': [{'id': 'R1', 'description': 'Texto'}],
                      'components': [{'id': 'A', 'name': 'Uno', 'tracesTo': ['R1']},
                                     {'id': 'B', 'name': 'Dos', 'tracesTo': []}],
                      'connectors': [{'source': 'A', 'target': 'B', 'type': 'usa'}]}
            (salida / '3_modelo_validado.json').write_text(json.dumps(modelo), encoding='utf-8')
            (salida / '4_codigo_final.puml').write_text(PUML, encoding='utf-8')
            reporte = raiz / 'reportes' / 'piloto.md'
            estado = ejecutar_fase5(['--dataset', str(raiz / 'dataset'), '--salidas', str(raiz / 'salidas'),
                                    '--sin-render', '--proveedor-juez', 'codex', '--codex-bin', '/codex-prueba',
                                    '--juez-l1', '--juez-l2', '--reporte', str(reporte)])
            self.assertEqual(estado, 0)
            dimensiones = json.loads(reporte.with_suffix('.json').read_text())['projects'][0]['dimensions']
            self.assertEqual(dimensiones['l1']['status'], 'passed')
            self.assertEqual(dimensiones['l2']['status'], 'passed')
            self.assertTrue((reporte.parent / 'piloto_BENCHMARK.csv').is_file())
            self.assertEqual(consulta.call_count, 3)

    def test_evaluadores_originales_y_cache_entre_puertos(self):
        with tempfile.TemporaryDirectory() as carpeta, patch('fase5.juez_codex.ClienteCodex.comprobar_sesion'), patch(
                'fase5.juez_codex.ClienteCodex.consultar', side_effect=respuesta_sintetica) as consulta:
            raiz = Path(carpeta)
            for intento in range(2):
                with crear_juez_codex('gpt-6.2-sol', 'medium', '/codex-prueba') as juez:
                    l1 = evaluar_l1_jerarquico(PUML, PUML, 'SRS', judge=juez, evidence_root=raiz)
                    l2 = evaluar_l2_semantico(PUML, 'SRS', REQUISITOS, judge=juez, evidence_root=raiz)
                self.assertEqual(l1['status'], 'passed')
                self.assertEqual(l1['metrics']['l1_edge_f1'], 1)
                self.assertEqual(l2['status'], 'passed')
                self.assertEqual(l2['metrics']['l2_completeness_score'], 4)
                self.assertEqual(l2['metrics']['l2_requirement_coverage_percent'], 100)
                self.assertEqual(l1['alignment_provenance']['judge']['transport'], 'codex-cli')
                self.assertEqual(l2['metrics']['judge_metadata']['reasoning_effort'], 'medium')
                if intento:
                    self.assertEqual(l1['alignment_source'], 'cache')
                    self.assertEqual(l2['source'], 'cache')
                    consulta.assert_not_called()
                else:
                    self.assertEqual(consulta.call_count, 3)
                    consulta.reset_mock()
            # El esfuerzo forma parte de la identidad de la caché.
            with crear_juez_codex('gpt-6.2-sol', 'high', '/codex-prueba') as juez:
                evaluar_l2_semantico(PUML, 'SRS', REQUISITOS, judge=juez, evidence_root=raiz)
            self.assertEqual(consulta.call_count, 2)

    def test_respuesta_invalida_no_produce_metricas_l1(self):
        with tempfile.TemporaryDirectory() as carpeta, patch('fase5.juez_codex.ClienteCodex.comprobar_sesion'), patch(
                'fase5.juez_codex.ClienteCodex.consultar', return_value='{}'):
            with crear_juez_codex('gpt-6.2-sol', 'medium', '/codex-prueba') as juez:
                resultado = evaluar_l1_jerarquico(PUML, PUML, 'SRS', judge=juez, evidence_root=Path(carpeta))
            self.assertEqual(resultado['status'], 'failed')
            self.assertNotIn('metrics', resultado)
