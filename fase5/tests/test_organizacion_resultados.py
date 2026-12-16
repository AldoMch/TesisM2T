"""Comprueba el consolidado, los proyectos y sus evidencias sin servicios externos."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fase5.reporte_validacion import ejecutar_fase5, PlantUmlRenderer
from . import test_verificacion_m2t as casos


class PruebasOrganizacionResultados(unittest.TestCase):
    def preparar_lote(self, raiz):
        """Crea proyectos homónimos en dos lenguajes y un candidato rechazado."""
        proyecto = casos.RequirementStateTests().setup_project(raiz)
        (proyecto.dataset_dir / 'checked_srs.md').write_text('SRS', encoding='utf-8')
        for origen, destino in [('dataset/JAVA/Test', 'dataset/Python/Test'),
                                ('output/JAVA/Test', 'output/Python/Test'),
                                ('dataset/JAVA/Test', 'dataset/JAVA/Rechazado'),
                                ('output/JAVA/Test', 'output/JAVA/Rechazado')]:
            shutil.copytree(raiz / origen, raiz / destino)
        (raiz / 'output/JAVA/Rechazado/reporte_de_errores_fase3.json').write_text(
            '{"detalles":["Rechazo de prueba"]}', encoding='utf-8')
        return ['--dataset', str(raiz / 'dataset'), '--salidas', str(raiz / 'output'),
                '--reporte', str(raiz / 'resultados/general/TODOS.md')]

    def test_lote_consolidado_y_reportes_individuales_sin_duplicar_consultas(self):
        with tempfile.TemporaryDirectory() as carpeta, patch.dict('os.environ', {
                'OPENAI_MODEL': 'simulado', 'OPENAI_BASE_URL': 'https://no-usar.invalid',
                'OPENAI_API_KEY': 'clave-simulada'}), patch('urllib.request.urlopen',
                side_effect=AssertionError('No debe consultarse la red')), patch(
                'fase5.reporte_validacion.evaluar_l1_jerarquico', return_value={
                    'status': 'passed', 'metrics': {'l1_edge_f1': 0.5}}) as l1, patch(
                'fase5.reporte_validacion.evaluar_l2_semantico', return_value={
                    'status': 'passed', 'metrics': {'l2_completeness_score': 3}}) as l2:
            raiz = Path(carpeta)
            argumentos = self.preparar_lote(raiz)
            self.assertEqual(ejecutar_fase5(argumentos + ['--sin-render', '--juez-l1', '--juez-l2']), 0)
            general = json.loads((raiz / 'resultados/general/TODOS.json').read_text())
            self.assertEqual(general['total_projects'], 3)
            self.assertEqual((l1.call_count, l2.call_count), (2, 2))
            for lenguaje, nombre in [('JAVA', 'Test'), ('Python', 'Test'), ('JAVA', 'Rechazado')]:
                destino = raiz / 'resultados/proyectos' / lenguaje / nombre
                individual = json.loads((destino / 'RESULTADOS_VALIDACION.json').read_text())
                self.assertEqual(individual['total_projects'], 1)
                self.assertEqual(individual['projects'][0]['paths']['language'], lenguaje)
                self.assertEqual(individual['verification_id'], general['verification_id'])
                self.assertEqual(individual['generated_at'], general['generated_at'])
                self.assertTrue((destino / 'RESULTADOS_VALIDACION_BENCHMARK.csv').is_file())
            for llamada in l1.call_args_list:
                self.assertIn(llamada.kwargs['evidence_root'], [
                    raiz / 'resultados/proyectos/JAVA/Test/evidencias_benchmark',
                    raiz / 'resultados/proyectos/Python/Test/evidencias_benchmark'])
            indice = (raiz / 'resultados/INDICE.md').read_text()
            self.assertIn('general/TODOS.md', indice)
            self.assertIn('proyectos/Python/Test/RESULTADOS_VALIDACION.md', indice)

    def test_destino_individual_no_puede_sobrescribir_el_dataset(self):
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            argumentos = self.preparar_lote(raiz)
            padre = raiz / 'resultados/proyectos/JAVA'
            padre.mkdir(parents=True)
            (padre / 'Test').symlink_to(raiz / 'dataset/JAVA/Test', target_is_directory=True)
            self.assertEqual(ejecutar_fase5(argumentos + ['--sin-render']), 2)
            self.assertFalse((raiz / 'dataset/JAVA/Test/RESULTADOS_VALIDACION.md').exists())

    def test_render_se_guarda_en_cada_proyecto(self):
        def ejecutar_motor(comando, **opciones):
            """Simula PlantUML y escribe un SVG nuevo para cada archivo temporal."""
            salida = '-checkonly -tsvg' if '-help' in comando else ''
            if '-tsvg' in comando:
                Path(comando[-1]).with_suffix('.svg').write_text('<svg>Prueba</svg>', encoding='utf-8')
            return subprocess.CompletedProcess(comando, 0, salida, '')

        renderizador = PlantUmlRenderer(['plantuml-simulado'], 'simulado', runner=ejecutar_motor)
        with tempfile.TemporaryDirectory() as carpeta, patch(
                'fase5.reporte_validacion.crear_renderizador', return_value=renderizador):
            raiz = Path(carpeta)
            argumentos = self.preparar_lote(raiz)
            self.assertEqual(ejecutar_fase5(argumentos), 0)
            general = json.loads((raiz / 'resultados/general/TODOS.json').read_text())
            for proyecto in general['projects']:
                if proyecto['paths']['name'] == 'Rechazado':
                    self.assertEqual(proyecto['dimensions']['render']['status'], 'not_run')
                    continue
                evidencia = Path(proyecto['dimensions']['render']['artifact'])
                esperado = raiz / 'resultados/proyectos' / proyecto['paths']['language'] / 'Test/evidencias_fase5'
                self.assertEqual(evidencia.parent, esperado)
                self.assertEqual(evidencia.read_text(), '<svg>Prueba</svg>')
