"""Prueba la nueva entrada y su recorrido por F2/F3 sin consultas reales."""
import json
import shutil
import subprocess
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from fase1_generacion import (construir_prompt, ejecutar_fase_1_batch, leer_requisitos,
                              main, NOMBRE_CANDIDATO)
from fase2_parseo import ejecutar_fase_2_batch
from fase3_validacion import validate_candidate, validar_candidato_contextual, process_project


def catalogo():
    """Incluye procedencia con y sin IDs para comprobar que no se inventan fuentes."""
    return [{'req_id': 'R1', 'requirement': 'Registrar usuario.', 'category': 'Identity and security',
             'source': {'file': 'checked_srs.md', 'ids': ['FR-001'], 'lines': [10]}},
            {'req_id': 'R2', 'requirement': 'Guardar datos íntegros.', 'category': 'Data management',
             'source': {'file': 'documento.md', 'ids': [], 'lines': [20],
                        'additional_sources': [{'file': 'anexo.md', 'ids': [], 'lines': [3]}]}}]


def candidato():
    """Representa el mismo catálogo mediante dos componentes relacionados."""
    return {'requirements': [{'id': r['req_id'], 'description': r['requirement']} for r in catalogo()],
            'components': [{'id': 'A', 'name': 'Usuarios', 'layer': 'business',
                            'responsibility': 'Registrar usuario.', 'tracesTo': ['R1']},
                           {'id': 'B', 'name': 'Datos', 'layer': 'data',
                            'responsibility': 'Guardar datos íntegros.', 'tracesTo': ['R2']}],
            'connectors': [{'source': 'A', 'target': 'B', 'type': 'guarda datos'}]}


class PruebasContextoFase1(unittest.TestCase):
    def preparar_dataset(self, raiz):
        """Prepara una entrada y documentos que nunca deben enviarse al modelo."""
        dataset = raiz / 'dataset'
        proyecto = dataset / 'JAVA/Prueba'
        (proyecto / 'AD').mkdir(parents=True)
        archivo = proyecto / 'req_final.jsonl'
        archivo.write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in catalogo()), encoding='utf-8')
        (proyecto / 'checked_srs.md').write_text('CONTENIDO_SRS_NO_ENVIAR')
        (proyecto / 'AD/ad.puml').write_text('VERDAD_DE_REFERENCIA_NO_ENVIAR')
        return dataset, archivo

    def test_preparacion_no_crea_cliente_ni_candidato_y_conserva_metadatos(self):
        with tempfile.TemporaryDirectory() as carpeta, patch('fase1_generacion.GeneradorGemini',
                side_effect=AssertionError('No debe crearse el cliente')), patch('fase1_generacion.GeneradorCodex',
                side_effect=AssertionError('No debe abrirse Codex')):
            raiz = Path(carpeta)
            dataset, fuente = self.preparar_dataset(raiz)
            antes = fuente.read_bytes()
            salidas = raiz / 'experimento/salidas'
            self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, proyectos=['JAVA/Prueba']), 0)
            entrada = raiz / 'experimento/entradas/JAVA/Prueba'
            mensaje = (entrada / 'entrada_modelo.txt').read_text()
            self.assertIn('additional_sources', mensaje)
            self.assertIn('"ids": []', mensaje)
            self.assertIn('Identity and security', mensaje)
            self.assertNotIn('CONTENIDO_SRS_NO_ENVIAR', mensaje)
            self.assertNotIn('VERDAD_DE_REFERENCIA_NO_ENVIAR', mensaje)
            self.assertEqual((entrada / 'req_final.jsonl').read_bytes(), antes)
            self.assertEqual(fuente.read_bytes(), antes)
            self.assertFalse((salidas / 'JAVA/Prueba' / NOMBRE_CANDIDATO).exists())
            configuracion = json.loads((entrada / 'configuracion.json').read_text())
            self.assertEqual(configuracion['provider'], 'codex')
            self.assertEqual(configuracion['auth'], 'chatgpt')
            self.assertIsNone(configuracion['temperature'])
            self.assertTrue((entrada / 'esquema_respuesta.json').is_file())

    def test_misma_instruccion_para_control_basico_y_metadatos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            configuraciones = []
            for contexto in ('basico', 'metadatos'):
                self.assertEqual(ejecutar_fase_1_batch(dataset, raiz / contexto / 'salidas', contexto,
                                                     ['JAVA/Prueba']), 0)
                configuraciones.append(json.loads((raiz / contexto / 'entradas/JAVA/Prueba/configuracion.json').read_text()))
            self.assertEqual(configuraciones[0]['system_sha256'], configuraciones[1]['system_sha256'])
            self.assertNotEqual(configuraciones[0]['user_sha256'], configuraciones[1]['user_sha256'])
            self.assertEqual(configuraciones[0]['source_sha256'], configuraciones[1]['source_sha256'])

    def test_generacion_simulada_materializa_y_valida_un_solo_candidato(self):
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            salidas = raiz / 'experimento/salidas'
            generador = Mock()
            generador.generar.return_value = json.dumps(candidato(), ensure_ascii=False)
            self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, proyectos=['JAVA/Prueba'],
                              generar=True, generador=generador, pausa=0), 0)
            generador.generar.assert_called_once()
            self.assertEqual(len(list(salidas.rglob(NOMBRE_CANDIDATO))), 1)
            ejecutar_fase_2_batch(salidas)
            proyecto = salidas / 'JAVA/Prueba'
            fuente = raiz / 'experimento/entradas/JAVA/Prueba/req_final.jsonl'
            self.assertIn('válido', process_project(proyecto, ruta_requisitos=fuente))
            self.assertEqual(json.loads((proyecto / '3_modelo_validado.json').read_text()), candidato())
            # Repetir el comando conserva la respuesta y no abre otro cliente.
            with patch('fase1_generacion.GeneradorGemini', side_effect=AssertionError('Cliente innecesario')):
                self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, proyectos=['JAVA/Prueba'], generar=True), 0)

    def test_catalogo_cambiado_no_reutiliza_contexto_ni_consulta(self):
        with tempfile.TemporaryDirectory() as carpeta, patch('fase1_generacion.GeneradorGemini') as cliente:
            raiz = Path(carpeta)
            dataset, fuente = self.preparar_dataset(raiz)
            salidas = raiz / 'experimento/salidas'
            ejecutar_fase_1_batch(dataset, salidas)
            fuente.write_text(fuente.read_text().replace('Registrar usuario.', 'Registrar pagos.'))
            with self.assertRaisesRegex(ValueError, 'otra carpeta'):
                ejecutar_fase_1_batch(dataset, salidas, generar=True)
            cliente.assert_not_called()

    def test_recorrido_simulado_hasta_fase5_enriquecida(self):
        from fase4_m2t import process_project as transformar, generate_plantuml
        from fase5.reporte_validacion import ProjectPaths, preparar_reporte_proyecto
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            dataset, archivo = self.preparar_dataset(raiz)
            registros = catalogo()
            registros[1]['source']['ids'] = ['FR-002']
            archivo.write_text(''.join(json.dumps(r)+'\n' for r in registros))
            (archivo.parent / 'checked_srs.md').write_text('| FR-001 | Registrar usuario |\n| FR-002 | Guardar datos |')
            (archivo.parent / 'AD/ad.puml').write_text(generate_plantuml(candidato()))
            salidas = raiz / 'experimento/salidas'
            generador = Mock()
            generador.generar.return_value = json.dumps(candidato())
            self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, generar=True, generador=generador, pausa=0), 0)
            ejecutar_fase_2_batch(salidas)
            proyecto = salidas / 'JAVA/Prueba'
            fuente = raiz / 'experimento/entradas/JAVA/Prueba/req_final.jsonl'
            self.assertIn('válido', process_project(proyecto, ruta_requisitos=fuente))
            self.assertIn('transformado', transformar(proyecto, ruta_requisitos=fuente))
            reporte = preparar_reporte_proyecto(ProjectPaths('JAVA', 'Prueba', archivo.parent, proyecto), formato='enriquecido')
            self.assertTrue(all(reporte.dimensions[k]['status']=='passed' for k in ('prior', 'requirements', 'grammar', 'fidelity')))
            self.assertEqual(reporte.dimensions['l1']['status'], 'not_run')
            self.assertEqual(reporte.dimensions['l2']['status'], 'not_run')

    def test_no_sobrescribe_salidas_originales(self):
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            with patch('fase1_generacion.RAIZ', raiz), self.assertRaisesRegex(ValueError, 'salidas originales'):
                ejecutar_fase_1_batch(dataset, raiz / 'salidas_evaluacion')
            self.assertFalse((raiz / 'entradas').exists())

    def test_fallo_proveedor_no_deja_un_candidato_ficticio(self):
        with tempfile.TemporaryDirectory() as carpeta, patch('fase1_generacion.time.sleep'):
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            salidas = raiz / 'experimento/salidas'
            generador = Mock()
            generador.generar.side_effect = RuntimeError('Fallo simulado')
            self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, generar=True, generador=generador,
                                                 pausa=0, proveedor='gemini'), 1)
            self.assertEqual(generador.generar.call_count, 3)
            self.assertFalse(list(salidas.rglob(NOMBRE_CANDIDATO)))

    def test_generacion_cli_requiere_seleccion_explicita(self):
        with self.assertRaises(SystemExit) as error:
            main(['--generar'])
        self.assertEqual(error.exception.code, 2)

    def test_catalogos_duplicados_o_incompletos_se_rechazan(self):
        with tempfile.TemporaryDirectory() as carpeta:
            archivo = Path(carpeta) / 'req_final.jsonl'
            for registros in [[catalogo()[0]]*2, [{'req_id': 'R1'}]]:
                archivo.write_text(''.join(json.dumps(r)+'\n' for r in registros))
                with self.assertRaises(ValueError):
                    leer_requisitos(archivo, exigir_metadatos=True)

    def test_codex_genera_un_candidato_compatible_con_fases2_y3(self):
        def ejecutar(comando, **opciones):
            """Simula el CLI, incluyendo autenticación y escritura de la respuesta JSON."""
            for nombre in ('OPENAI_API_KEY', 'CODEX_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY'):
                self.assertNotIn(nombre, opciones['env'])
            if 'login' in comando:
                return subprocess.CompletedProcess(comando, 0, 'Logged in using ChatGPT', '')
            self.assertIn('forced_login_method="chatgpt"', comando)
            self.assertIn('model_reasoning_effort="medium"', comando)
            self.assertIn('gpt-6.2-sol', comando)
            self.assertIn('contrato arquitectónico contextual', opciones['input'])
            self.assertNotIn('Realiza únicamente la evaluación solicitada', opciones['input'])
            esquema = json.loads(Path(comando[comando.index('--output-schema')+1]).read_text())
            self.assertEqual(set(esquema['required']), {'requirements', 'components', 'connectors'})
            campos = esquema['properties']['components']['items']['required']
            self.assertTrue({'layer', 'responsibility', 'tracesTo'}.issubset(campos))
            Path(comando[comando.index('--output-last-message')+1]).write_text(json.dumps(candidato()))
            return subprocess.CompletedProcess(comando, 0, '', '')

        with tempfile.TemporaryDirectory() as carpeta, patch.dict('os.environ', {
                'OPENAI_API_KEY': 'no-usar', 'GEMINI_API_KEY': 'no-usar', 'GOOGLE_API_KEY': 'no-usar'}), patch(
                'fase5.juez_codex.subprocess.run', side_effect=ejecutar) as proceso, patch(
                'fase1_generacion.GeneradorGemini', side_effect=AssertionError('No debe usarse Gemini')):
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            salidas = raiz / 'codex/salidas'
            self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, generar=True,
                              codex_bin=Path('/codex-prueba'), pausa=0), 0)
            self.assertEqual(proceso.call_count, 2)
            ejecutar_fase_2_batch(salidas)
            fuente = raiz / 'codex/entradas/JAVA/Prueba/req_final.jsonl'
            self.assertIn('válido', process_project(salidas / 'JAVA/Prueba', ruta_requisitos=fuente))

    def test_cambiar_proveedor_no_modifica_una_preparacion_gemini_existente(self):
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            salidas = raiz / 'gemini/salidas'
            ejecutar_fase_1_batch(dataset, salidas, proveedor='gemini')
            entrada = raiz / 'gemini/entradas'
            antes = {p: p.read_bytes() for p in entrada.rglob('*') if p.is_file()}
            config = json.loads(next(entrada.rglob('configuracion.json')).read_text())
            self.assertEqual(config['provider'], 'gemini')
            self.assertEqual(config['temperature'], 0.2)
            self.assertNotIn('reasoning_effort', config)
            with self.assertRaisesRegex(ValueError, 'otra carpeta'):
                ejecutar_fase_1_batch(dataset, salidas, proveedor='codex')
            self.assertEqual(antes, {p: p.read_bytes() for p in entrada.rglob('*') if p.is_file()})

    def test_limite_de_codex_detiene_el_lote_sin_recurrir_a_gemini(self):
        def ejecutar(comando, **opciones):
            """Devuelve un límite de uso en la primera consulta real simulada."""
            return subprocess.CompletedProcess(comando, 0, 'Logged in using ChatGPT', '') if 'login' in comando else (
                   subprocess.CompletedProcess(comando, 1, '', 'You have hit your usage limit'))

        with tempfile.TemporaryDirectory() as carpeta, patch('fase5.juez_codex.subprocess.run',
                side_effect=ejecutar) as proceso, patch('fase1_generacion.GeneradorGemini',
                side_effect=AssertionError('No debe recurrir a Gemini')):
            raiz = Path(carpeta)
            dataset, archivo = self.preparar_dataset(raiz)
            shutil.copytree(archivo.parent, dataset / 'JAVA/Segundo')
            salidas = raiz / 'codex/salidas'
            self.assertEqual(ejecutar_fase_1_batch(dataset, salidas, generar=True,
                             codex_bin=Path('/codex-prueba'), pausa=0), 1)
            self.assertEqual(proceso.call_count, 2)
            self.assertFalse(list(salidas.rglob(NOMBRE_CANDIDATO)))

    def test_codex_rechaza_sesion_de_api_antes_de_generar(self):
        with tempfile.TemporaryDirectory() as carpeta, patch('fase5.juez_codex.subprocess.run',
                return_value=subprocess.CompletedProcess([], 0, 'Logged in using API key', '')) as proceso:
            raiz = Path(carpeta)
            dataset, _ = self.preparar_dataset(raiz)
            with self.assertRaisesRegex(ValueError, 'sesión de ChatGPT'):
                ejecutar_fase_1_batch(dataset, raiz / 'codex/salidas', generar=True, codex_bin='/codex-prueba')
            proceso.assert_called_once()


class PruebasValidacionContextual(unittest.TestCase):
    def test_catalogo_identico_y_campos_explicitos_pasan(self):
        self.assertEqual(validar_candidato_contextual(candidato(), catalogo()), [])

    def test_omision_con_cobertura_declarada_completa_no_pasa(self):
        modelo = candidato()
        modelo['requirements'].pop()
        modelo['components'][1]['tracesTo'] = ['R1']
        self.assertEqual(validate_candidate(modelo), [])
        self.assertTrue(any('omitidos' in error for error in validar_candidato_contextual(modelo, catalogo())))

    def test_texto_modificado_con_mismos_ids_no_pasa(self):
        modelo = candidato()
        modelo['requirements'][0]['description'] = 'Versión resumida.'
        self.assertTrue(any('modificado' in error for error in validar_candidato_contextual(modelo, catalogo())))

    def test_campos_arquitectonicos_y_trazas_no_pueden_faltar(self):
        for campo in ('name', 'layer', 'responsibility', 'tracesTo'):
            modelo = candidato()
            modelo['components'][0].pop(campo)
            with self.subTest(campo=campo):
                self.assertTrue(any(campo in error for error in validar_candidato_contextual(modelo, catalogo())))
        modelo = candidato()
        modelo['connectors'][0].pop('type')
        self.assertTrue(any('type' in error for error in validar_candidato_contextual(modelo, catalogo())))

    def test_fuente_no_disponible_impide_aprobar(self):
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            (raiz / '2_candidato_materializado.json').write_text(json.dumps(candidato()))
            self.assertIn('rechazado', process_project(raiz, ruta_requisitos=raiz / 'ausente.jsonl'))
            self.assertFalse((raiz / '3_modelo_validado.json').exists())
