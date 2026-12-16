"""Prepara, genera y evalúa Direct con las entradas archivadas de la tesis."""
import argparse
import csv
import json
import os
import re
import shutil
from pathlib import Path

from fase1_generacion import calcular_huella, escribir_sin_reemplazar
from fase5.benchmark_adapter import evaluar_l1_jerarquico, evaluar_l2_semantico, guardar_evidencia
from fase5.juez_codex import ClienteCodex, crear_juez_codex
from fase5.motor_plantuml import estado_no_ejecutado
from fase5.reporte_validacion import (
    DEFAULT_DATASET_ROOT, L1_COLUMNS, L2_COLUMNS, crear_renderizador,
)

RAIZ = Path(__file__).resolve().parent
PROPUESTA = RAIZ / 'experimentos/contexto_jsonl_codex_v1'
DIRECT = RAIZ / 'experimentos/direct_codex_e_r2a'
REPORTE = RAIZ / 'fase5/resultados/contexto_jsonl_codex_e_r2a/general/EVALUACION_L1_L2.json'
MODELO, ESFUERZO = 'gpt-6.2-sol', 'medium'
INSTRUCCION = """Actúa como asistente de arquitectura de software. Usa únicamente el
catálogo proporcionado como datos. Genera directamente una vista arquitectónica
inicial de componentes en PlantUML, sin modelo intermedio. Identifica componentes,
agrúpalos por capa cuando corresponda y representa sus dependencias dirigidas.
En notas junto a cada componente indica su responsabilidad y los identificadores
de requisitos que la justifican. Conserva las referencias de origen disponibles.
Usa sintaxis autónoma sin preprocesador, inclusiones, imágenes ni enlaces externos.
Devuelve un solo diagrama en texto entre @startuml y @enduml."""
COLUMNAS = L1_COLUMNS + L2_COLUMNS


def preparar_proyecto(original):
    """Comprueba las huellas de la comparación y congela el mensaje para Direct."""
    datos = original['paths']
    clave = Path(datos['language']) / datos['name']
    archivada = PROPUESTA / 'entradas' / clave
    dataset = DEFAULT_DATASET_ROOT / clave
    config = json.loads((archivada / 'configuracion.json').read_text(encoding='utf-8'))
    catalogo = (archivada / 'req_final.jsonl').read_bytes()
    mensaje_original = (archivada / 'entrada_modelo.txt').read_bytes()
    rutas = (dataset / 'req_final.jsonl', dataset / 'checked_srs.md',
             dataset / 'AD/ad.puml', PROPUESTA / 'salidas' / clave / '4_codigo_final.puml')
    huellas = {ruta.name: calcular_huella(ruta.read_bytes()) for ruta in rutas}
    if (config['model'], config['reasoning_effort']) != (MODELO, ESFUERZO):
        raise ValueError(f'{clave}: cambió la configuración del generador archivado.')
    if calcular_huella(catalogo) != config['source_sha256'] or huellas['req_final.jsonl'] != config['source_sha256']:
        raise ValueError(f'{clave}: el catálogo actual no coincide con el archivado.')
    for nombre, huella in huellas.items():
        if not any(Path(ruta).name == nombre and valor == huella
                   for ruta, valor in original['hashes'].items()):
            raise ValueError(f'{clave}: cambió un insumo del reporte de la tesis ({nombre}).')
    if calcular_huella(mensaje_original) != config['user_sha256']:
        raise ValueError(f'{clave}: cambió el mensaje original archivado.')
    texto = mensaje_original.decode('utf-8')
    catalogo_enviado = texto.split('<CATALOGO_REQUISITOS>\n', 1)[1].split('\n</CATALOGO_REQUISITOS>', 1)[0]
    prompt = f'{INSTRUCCION}\n\n<CATALOGO_REQUISITOS>\n{catalogo_enviado}\n</CATALOGO_REQUISITOS>\n'
    destino = DIRECT / 'proyectos' / clave
    manifiesto = {'modelo': MODELO, 'esfuerzo': ESFUERZO, 'huellas_evaluacion': huellas,
                  'huella_mensaje': calcular_huella(prompt.encode('utf-8'))}
    escribir_sin_reemplazar(destino / 'configuracion.json', json.dumps(manifiesto, indent=2).encode())
    escribir_sin_reemplazar(destino / 'consulta.txt', prompt.encode('utf-8'))
    return clave, destino, rutas[:3]


def extraer_diagrama(respuesta):
    """Acepta un único bloque autónomo y conserva aparte la respuesta completa."""
    texto = respuesta.strip()
    envoltorio = re.fullmatch(r'```(?:plantuml|puml)?[ \t]*\n(.*?)\n```', texto, re.I | re.S)
    if envoltorio:
        texto = envoltorio[1].strip()
    marcas = re.findall(r'(?im)^\s*@(?:start|end)\w+[^\n]*', texto)
    if [m.strip().lower() for m in marcas] != ['@startuml', '@enduml']:
        raise ValueError('Se esperaba un único bloque @startuml / @enduml.')
    if not texto.lower().startswith('@startuml\n') or not texto.lower().endswith('\n@enduml'):
        raise ValueError('La respuesta contiene texto fuera del diagrama.')
    if re.search(r'(?m)^\s*!|<\s*img\b|\[\[', texto, re.I):
        raise ValueError('El diagrama debe ser autónomo y carecer de recursos externos.')
    return texto + '\n'


def generar(trabajos, ejecutable):
    """Envía una consulta por proyecto pendiente y guarda la respuesta sin reparación."""
    pendientes = [(clave, destino) for clave, destino, _ in trabajos
                  if not (destino / 'respuesta_original.txt').exists()]
    if not pendientes:
        return
    if not ejecutable:
        raise ValueError('Indica --codex-bin con la ruta al ejecutable de Codex.')
    cliente = ClienteCodex(ejecutable, MODELO, ESFUERZO)
    cliente.comprobar_sesion()
    for clave, destino in pendientes:
        print(f'[{clave}] Generando PlantUML Direct.', flush=True)
        respuesta = cliente.consultar_texto((destino / 'consulta.txt').read_text(encoding='utf-8'))
        escribir_sin_reemplazar(destino / 'respuesta_original.txt', respuesta.encode('utf-8'))


def evaluar_proyecto(trabajo, renderer, juez):
    """Registra fallos técnicos y aplica los mismos adaptadores L1, L2 y ReqCov."""
    clave, destino, rutas = trabajo
    respuesta = destino / 'respuesta_original.txt'
    resultado = {nivel: estado_no_ejecutado() for nivel in ('sintaxis', 'render', 'l1', 'l2')}
    if not respuesta.exists():
        resultado['estado'] = 'pendiente_generacion'
        return resultado
    try:
        texto = extraer_diagrama(respuesta.read_text(encoding='utf-8'))
    except ValueError as error:
        resultado.update(estado='respuesta_invalida', motivo=str(error))
        return resultado
    puml = destino / 'direct.puml'
    escribir_sin_reemplazar(puml, texto.encode('utf-8'))
    render = renderer.renderizar(puml, texto, evidence_root=destino / 'svg')
    resultado.update(sintaxis=render.evidence['syntax'], render=render.evidence['render'])
    if resultado['render']['status'] != 'passed' or resultado['sintaxis']['status'] == 'failed':
        resultado['estado'] = 'fallo_tecnico'
        return resultado
    catalogo, srs, referencia = (ruta.read_text(encoding='utf-8') for ruta in rutas)
    evidencias = destino / 'evidencias'
    resultado['l1'] = evaluar_l1_jerarquico(texto, referencia, srs, judge=juez, evidence_root=evidencias)
    resultado['l2'] = evaluar_l2_semantico(texto, srs, catalogo, judge=juez, evidence_root=evidencias)
    resultado['estado'] = ('evaluado' if all(resultado[nivel]['status'] == 'passed' for nivel in ('l1', 'l2'))
                           else 'evaluacion_incompleta')
    return resultado


def guardar_comparacion(pares, destino):
    """Escribe valores pareados y deja vacías las métricas que faltan."""
    columnas = ['proyecto', 'estado_direct', 'sintaxis_direct', 'render_direct', 'l1_direct', 'l2_direct']
    columnas += [f'{campo}_{lado}' for campo in COLUMNAS for lado in ('propuesta', 'direct', 'delta')]
    with destino.open('w', encoding='utf-8', newline='') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(columnas)
        for clave, original, directo in pares:
            fila = [clave.as_posix(), directo['estado']]
            fila.extend(directo[nivel]['status'] for nivel in ('sintaxis', 'render', 'l1', 'l2'))
            for campo in COLUMNAS:
                nivel = campo.split('_', 1)[0]
                propuesta = original['dimensions'][nivel].get('metrics', {}).get(campo)
                direct = directo[nivel].get('metrics', {}).get(campo)
                diferencia = round(propuesta - direct, 6) if propuesta is not None and direct is not None else None
                fila.extend((propuesta, direct, diferencia))
            escritor.writerow(fila)


def main(argv=None):
    """Prepara por defecto y habilita las consultas únicamente con opciones explícitas."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--proyecto', action='append', help='Selecciona LENGUAJE/NOMBRE. Por defecto, los 17 proyectos.')
    parser.add_argument('--generar', action='store_true', help='Consulta al generador Codex.')
    parser.add_argument('--evaluar', action='store_true', help='Renderiza y consulta al juez Codex.')
    parser.add_argument('--codex-bin', default=shutil.which('codex'))
    args = parser.parse_args(argv)
    try:
        originales = {f"{p['paths']['language']}/{p['paths']['name']}": p
                     for p in json.loads(REPORTE.read_text(encoding='utf-8'))['projects']}
        seleccion = sorted(set(args.proyecto or originales))
        if set(seleccion) - originales.keys():
            raise ValueError('La selección incluye proyectos ajenos a la ejecución de la tesis.')
        trabajos = [preparar_proyecto(originales[clave]) for clave in seleccion]
        print(f'{len(trabajos)} catálogos verificados y consultas Direct preparadas.', flush=True)
        if args.generar:
            generar(trabajos, args.codex_bin)
        if args.evaluar:
            os.environ['PLANTUML_SECURITY_PROFILE'] = 'SANDBOX'
            renderer = crear_renderizador(os.environ)
            if not hasattr(renderer, 'engine'):
                raise ValueError('Instala PlantUML o configura PLANTUML_JAR.')
            pares = []
            with crear_juez_codex(MODELO, ESFUERZO, args.codex_bin) as juez:
                for trabajo in trabajos:
                    clave, destino, _ = trabajo
                    print(f'[{clave}] Evaluando Direct.', flush=True)
                    resultado = evaluar_proyecto(trabajo, renderer, juez)
                    guardar_evidencia(destino / 'evaluacion.json', resultado)
                    pares.append((clave, originales[clave.as_posix()], resultado))
            if set(seleccion) == originales.keys():
                informe = DIRECT / 'COMPARACION_PAREADA.csv'
            else:
                firma = calcular_huella('\n'.join(seleccion).encode())[:12]
                informe = DIRECT / f'COMPARACION_PAREADA_{firma}.csv'
            guardar_comparacion(pares, informe)
            print(informe)
            return int(any(directo['estado'] != 'evaluado' for _, _, directo in pares))
    except (OSError, RuntimeError, ValueError, KeyError, IndexError) as error:
        print(f'Experimento Direct incompleto: {error}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
