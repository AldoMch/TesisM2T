"""Pruebas de conservación del grafo y del contrato de anotaciones del piloto."""
import copy
import json
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from collections import Counter
from unittest.mock import patch

from fase4_m2t import generar_plantuml_enriquecido, generate_plantuml
from fase5.verificacion_m2t import analizar_plantuml_generado, comparar_proyeccion
from fase5.reporte_validacion import ProjectPaths, ProjectReport, preparar_reporte_proyecto


def modelo_enriquecible():
    """Prepara un modelo pequeño con capas y responsabilidades explícitas."""
    return {'requirements': [{'id': 'R1', 'description': 'Guardar texto'}],
            'components': [{'id': 'A', 'name': 'Uno', 'layer': 'business',
                            'responsibility': 'Gestionar texto', 'tracesTo': ['R1']},
                           {'id': 'B', 'name': 'Dos', 'layer': 'data',
                            'responsibility': 'Persistir texto', 'tracesTo': ['R1']}],
            'connectors': [{'source': 'A', 'target': 'B', 'type': 'usa'}]}


FUENTES = [{'req_id': 'R1', 'requirement': 'Guardar texto', 'source': {'ids': ['FR-001']}}]
SRS = '| FR-001 | Guardar texto |'


class PruebasContratoEnriquecido(unittest.TestCase):
    def comparar(self, texto=None, fuentes=None, modelo=None):
        """Usa el verificador independiente para revisar la salida enriquecida."""
        modelo = modelo or modelo_enriquecible()
        texto = texto if texto is not None else generar_plantuml_enriquecido(modelo, FUENTES)
        return comparar_proyeccion(modelo, analizar_plantuml_generado(texto, formato='enriquecido'),
                                  requisitos_fuente=fuentes if fuentes is not None else FUENTES, srs=SRS)

    def test_conserva_grafo_y_modelo_sin_mutaciones(self):
        modelo = modelo_enriquecible()
        antes = copy.deepcopy(modelo)
        original = analizar_plantuml_generado(generate_plantuml(modelo))
        enriquecido = analizar_plantuml_generado(generar_plantuml_enriquecido(modelo, FUENTES), formato='enriquecido')
        self.assertEqual(Counter(original.components), Counter(enriquecido.components))
        self.assertEqual(Counter(original.connectors), Counter(enriquecido.connectors))
        self.assertEqual(modelo, antes)
        self.assertEqual(self.comparar()['status'], 'passed')

    def test_formato_enriquecido_requiere_seleccion_explicita(self):
        texto = generar_plantuml_enriquecido(modelo_enriquecible(), FUENTES)
        self.assertTrue(analizar_plantuml_generado(texto).errors)
        self.assertTrue(analizar_plantuml_generado(texto.replace('m2t-enriquecido-v1', 'm2t-enriquecido-v9'), formato='enriquecido').errors)

    def test_alteraciones_con_mismos_conteos_no_pasan(self):
        texto = generar_plantuml_enriquecido(modelo_enriquecible(), FUENTES)
        mutaciones = [texto.replace('Gestionar texto', 'Gestionar pagos'),
                      texto.replace('fuentes del requisito: FR-001', 'fuentes del requisito: FR-999', 1),
                      texto.replace('Traza declarada: R1;', 'Traza declarada: R2;', 1),
                      texto.replace('package "business"', 'package "presentation"'),
                      texto.replace('note right of A', 'note right of B'),
                      texto.replace('A --> B', 'B --> A'),
                      texto.replace('component "Uno" as A\n', '').replace('component "Dos" as B\n', 'component "Dos" as B\ncomponent "Uno" as A\n')]
        for mutacion in mutaciones:
            with self.subTest(texto=mutacion):
                self.assertEqual(self.comparar(mutacion)['status'], 'failed')

    def test_rechaza_notas_omitidas_o_adicionales(self):
        texto = generar_plantuml_enriquecido(modelo_enriquecible(), FUENTES)
        inicio, fin = texto.index('note right of A'), texto.index('end note') + len('end note\n')
        sin_nota = texto[:inicio] + texto[fin:]
        duplicada = texto[:fin] + texto[inicio:fin] + texto[fin:]
        self.assertEqual(self.comparar(sin_nota)['status'], 'failed')
        self.assertEqual(self.comparar(duplicada)['status'], 'failed')

    def test_fuentes_declaradas_deben_existir_en_el_srs(self):
        fuentes = copy.deepcopy(FUENTES)
        fuentes[0]['source']['ids'] = ['FR-999']
        texto = generar_plantuml_enriquecido(modelo_enriquecible(), fuentes)
        resultado = self.comparar(texto, fuentes)
        self.assertEqual(resultado['status'], 'failed')
        self.assertIn('no existe en el SRS', resultado['annotations']['source_errors'][0])

    def test_catalogo_sin_id_de_origen_conserva_la_traza(self):
        fuentes = copy.deepcopy(FUENTES)
        fuentes[0]['source']['ids'] = []
        texto = generar_plantuml_enriquecido(modelo_enriquecible(), fuentes)
        self.assertIn('Traza declarada: R1; fuentes del requisito: sin identificador de origen en el catálogo', texto)
        self.assertEqual(self.comparar(texto, fuentes)['status'], 'passed')
        texto_alterado = texto.replace('sin identificador de origen en el catálogo', 'FR-001')
        self.assertEqual(self.comparar(texto_alterado, fuentes)['status'], 'failed')

    def test_escapes_no_inyectan_bloques_plantuml(self):
        modelo = modelo_enriquecible()
        modelo['components'][0].update(name='Uno "\\ ñ', layer='business "\\ ñ',
                                     responsibility='Texto\nend note\n!include secreto')
        self.assertEqual(self.comparar(modelo=modelo)['status'], 'passed')

    def test_no_inventa_capas_o_responsabilidades_ausentes(self):
        for campo in ('layer', 'responsibility'):
            modelo = modelo_enriquecible()
            modelo['components'][0].pop(campo)
            with self.assertRaisesRegex(ValueError, 'falta ' + campo):
                generar_plantuml_enriquecido(modelo, FUENTES)

    def test_fase5_no_consulta_al_juez_si_se_altera_una_nota(self):
        with tempfile.TemporaryDirectory() as carpeta, patch(
                'fase5.reporte_validacion.evaluar_l1_jerarquico') as l1, patch(
                'fase5.reporte_validacion.evaluar_l2_semantico') as l2:
            raiz = Path(carpeta)
            dataset, salida = raiz / 'dataset', raiz / 'salida'
            (dataset / 'AD').mkdir(parents=True)
            salida.mkdir()
            modelo = modelo_enriquecible()
            (dataset / 'req_final.jsonl').write_text(json.dumps(FUENTES[0])+'\n')
            (dataset / 'checked_srs.md').write_text(SRS)
            (dataset / 'AD/ad.puml').write_text(generate_plantuml(modelo))
            (salida / '3_modelo_validado.json').write_text(json.dumps(modelo))
            (salida / '4_codigo_final.puml').write_text(
                generar_plantuml_enriquecido(modelo, FUENTES).replace('Gestionar texto', 'Inventado'))
            reporte = preparar_reporte_proyecto(ProjectPaths('JAVA', 'Prueba', dataset, salida),
                      l1_judge=object(), l2_judge=object(), evidence_root=raiz / 'evidencias', formato='enriquecido')
            self.assertEqual(reporte.dimensions['fidelity']['status'], 'failed')
            l1.assert_not_called()
            l2.assert_not_called()

    def test_reanudar_piloto_completo_conserva_metricas_sin_abrir_codex(self):
        from fase5.piloto_m2t import ejecutar_piloto, PROYECTOS
        with tempfile.TemporaryDirectory() as carpeta, ExitStack() as dobles:
            raiz = Path(carpeta)
            manifest = {'judge': {'model': 'simulado', 'reasoning_effort': 'medium'}, 'status': 'completed'}
            reports = []
            for variante in ('original', 'enriquecido'):
                for nombre in PROYECTOS:
                    report = ProjectReport(ProjectPaths('JAVA', nombre, raiz / 'dataset', raiz / variante / nombre))
                    report.dimensions = {k: {'status': 'passed'} for k in
                        ('prior', 'requirements', 'grammar', 'fidelity', 'syntax', 'render', 'l1', 'l2')}
                    report.dimensions['l1']['metrics'] = {'l1_edge_f1': 0.25}
                    reports.append(report)
            dobles.enter_context(patch('fase5.piloto_m2t.preparar_piloto', return_value=manifest))
            dobles.enter_context(patch('fase5.piloto_m2t.comprobar_integridad'))
            preparar = dobles.enter_context(patch('fase5.piloto_m2t.preparar_reporte_proyecto', side_effect=reports))
            for funcion in ('crear_renderizador', 'renderizar_diagramas_validos',
                            'guardar_resultados_organizados', 'guardar_evidencia', 'guardar_comparacion'):
                dobles.enter_context(patch('fase5.piloto_m2t.' + funcion))
            codex = dobles.enter_context(patch('fase5.juez_codex.crear_juez_codex',
                                               side_effect=AssertionError('No debe abrirse Codex')))
            self.assertEqual(ejecutar_piloto(['--destino', str(raiz), '--evaluar']), 0)
            codex.assert_not_called()
            self.assertEqual(manifest['status'], 'completed')
            self.assertTrue(all(call.kwargs['l1_judge'] is not None for call in preparar.call_args_list))
            self.assertTrue(all(r.dimensions['l1']['metrics']['l1_edge_f1'] == 0.25 for r in reports))
