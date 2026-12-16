"""Compara la proyección plana y la enriquecida usando los mismos modelos."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from fase4_m2t import generar_plantuml_enriquecido
from .benchmark_adapter import (JudgeSettings, ControlConsultas, evaluar_l1_jerarquico,
                                evaluar_l2_semantico, guardar_evidencia)
from .reporte_validacion import (REPOSITORY_ROOT, ProjectPaths, preparar_reporte_proyecto,
    crear_renderizador, renderizar_diagramas_validos, guardar_resultados_organizados,
    L1_COLUMNS, L2_COLUMNS)

PROYECTOS = ('SmartRecipe', 'ModelSharePlatform')
REPORTE_BASE = REPOSITORY_ROOT / 'fase5/resultados/codex/general/TODOS_L1_L2.json'
DESTINO = REPOSITORY_ROOT / 'fase5/resultados/piloto_m2t/v1'


def huella(datos):
    """Identifica los bytes de una entrada o salida del experimento."""
    return hashlib.sha256(datos).hexdigest()


def escribir_inmutable(destino, datos):
    """Permite reanudar el piloto sin sobrescribir una instantánea diferente."""
    if destino.exists():
        if destino.read_bytes() != datos:
            raise ValueError(f'El archivo del piloto cambió; utiliza otro destino: {destino}')
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(datos)


def preparar_piloto(destino, reporte_base=REPORTE_BASE):
    """Congela las entradas y las evidencias originales antes de generar la variante."""
    destino = destino.resolve()
    base = json.loads(reporte_base.read_text(encoding='utf-8'))
    seleccion = {p['paths']['name']: p for p in base['projects']
                 if p['paths']['language'] == 'JAVA' and p['paths']['name'] in PROYECTOS}
    if set(seleccion) != set(PROYECTOS):
        raise ValueError('El consolidado debe contener SmartRecipe y ModelSharePlatform.')
    if destino.exists() and not (destino / 'MANIFIESTO.json').is_file():
        raise ValueError('El destino ya existe y no es un piloto identificado; usa otra carpeta.')
    fuentes, configuraciones = {}, []
    for nombre in PROYECTOS:
        proyecto = seleccion[nombre]
        if any(proyecto['dimensions'][clave]['status'] != 'passed' for clave in
               ('prior', 'requirements', 'grammar', 'fidelity', 'l1', 'l2')):
            raise ValueError(f'{nombre}: la línea base debe tener revisión local y evaluaciones válidas.')
        meta = proyecto['dimensions']['l2']['metrics'].get('judge_metadata', {})
        if meta.get('transport') != 'codex-cli' or meta.get('auth') != 'chatgpt':
            raise ValueError('El piloto requiere una línea base evaluada con Codex y ChatGPT.')
        configuraciones.append((meta.get('model'), meta.get('reasoning_effort')))
        for ruta, valor in proyecto['hashes'].items():
            archivo = Path(ruta)
            archivo = archivo if archivo.is_absolute() else REPOSITORY_ROOT / archivo
            if huella(archivo.read_bytes()) != valor:
                raise ValueError(f'La entrada ya no coincide con la línea base: {archivo}')
            fuentes[str(archivo.resolve())] = valor
    if len(set(configuraciones)) != 1 or not all(configuraciones[0]):
        raise ValueError('Los dos proyectos deben compartir modelo y esfuerzo de razonamiento.')
    modelo, esfuerzo = configuraciones[0]
    if esfuerzo not in {'low', 'medium', 'high'}:
        raise ValueError('Esfuerzo de razonamiento no admitido por este piloto.')
    protegidas = [REPOSITORY_ROOT / 'salidas_evaluacion', REPOSITORY_ROOT / 'R2ABench',
                  reporte_base.parent]
    if any(destino == p.resolve() or destino.is_relative_to(p.resolve()) for p in protegidas):
        raise ValueError('El piloto debe quedar fuera de las entradas y los reportes de referencia.')
    anterior = json.loads((destino / 'MANIFIESTO.json').read_text()) if destino.exists() else None
    if anterior and (anterior['source_hashes'] != fuentes or anterior['judge'] != {'model': modelo, 'reasoning_effort': esfuerzo}):
        raise ValueError('Las entradas o la configuración cambiaron; prepara otra carpeta de piloto.')
    destino.mkdir(parents=True, exist_ok=True)
    manifest = anterior or {
        'created_at': datetime.now(ZoneInfo('America/Lima')).isoformat(),
        'source_report': str(reporte_base.resolve()), 'source_verification_id': base['verification_id'],
        'source_hashes': fuentes, 'judge': {'model': modelo, 'reasoning_effort': esfuerzo},
        'projects': list(PROYECTOS), 'status': 'prepared',
        'intervention': 'Capas, responsabilidades y trazas declaradas; mismo JSON y mismas relaciones.',
        'artifacts': {},
    }
    # Identifica la carpeta incluso si se interrumpe la preparación de un archivo posterior.
    guardar_evidencia(destino / 'MANIFIESTO.json', manifest)
    for nombre in PROYECTOS:
        proyecto = seleccion[nombre]
        entrada = Path(proyecto['paths']['dataset_dir'])
        salida = Path(proyecto['paths']['output_dir'])
        entrada = entrada if entrada.is_absolute() else REPOSITORY_ROOT / entrada
        salida = salida if salida.is_absolute() else REPOSITORY_ROOT / salida
        for relativo in ('req_final.jsonl', 'checked_srs.md', 'AD/ad.puml'):
            objetivo = destino / 'entradas/JAVA' / nombre / relativo
            contenido = (entrada / relativo).read_bytes()
            escribir_inmutable(objetivo, contenido)
            manifest['artifacts'][str(objetivo.relative_to(destino))] = huella(contenido)
        datos_modelo = (salida / '3_modelo_validado.json').read_bytes()
        requisitos = [json.loads(linea) for linea in (entrada / 'req_final.jsonl').read_text().splitlines() if linea.strip()]
        enriquecido = generar_plantuml_enriquecido(json.loads(datos_modelo), requisitos).encode('utf-8')
        for variante, puml in [('original', (salida / '4_codigo_final.puml').read_bytes()), ('enriquecido', enriquecido)]:
            carpeta = destino / variante / 'salidas/JAVA' / nombre
            for archivo, datos in [('3_modelo_validado.json', datos_modelo), ('4_codigo_final.puml', puml)]:
                objetivo = carpeta / archivo
                escribir_inmutable(objetivo, datos)
                manifest['artifacts'][str(objetivo.relative_to(destino))] = huella(datos)
        for nivel, clave in [('l1', 'alignment_file'), ('l2', 'evidence_file')]:
            fuente = Path(proyecto['dimensions'][nivel][clave])
            fuente = fuente if fuente.is_absolute() else REPOSITORY_ROOT / fuente
            if not fuente.name.startswith(nivel + '-'):
                raise ValueError('La evidencia original debe proceder de la caché de Fase 5.')
            objetivo = destino / 'original/resultados/proyectos/JAVA' / nombre / 'evidencias_benchmark' / fuente.name
            contenido = fuente.read_bytes()
            escribir_inmutable(objetivo, contenido)
            manifest['artifacts'][str(objetivo.relative_to(destino))] = huella(contenido)
    escribir_inmutable(destino / 'RESULTADOS_ANTERIORES.json', json.dumps({
        'source_verification_id': base['verification_id'], 'projects': [seleccion[n] for n in PROYECTOS]
    }, ensure_ascii=False, indent=2).encode('utf-8'))
    guardar_evidencia(destino / 'MANIFIESTO.json', manifest)
    return manifest


def comprobar_integridad(destino, manifest):
    """Comprueba que el experimento conserva los originales y sus instantáneas."""
    for ruta, valor in manifest['source_hashes'].items():
        if huella(Path(ruta).read_bytes()) != valor:
            raise ValueError('Se modificó una entrada original durante el piloto: ' + ruta)
    for ruta, valor in manifest['artifacts'].items():
        if huella((destino / ruta).read_bytes()) != valor:
            raise ValueError('Se modificó un artefacto congelado del piloto: ' + ruta)


def guardar_comparacion(destino, originales, enriquecidos, manifest):
    """Presenta las diferencias sin considerar una consulta fallida como cero."""
    filas = []
    for nombre, original, enriquecido in zip(PROYECTOS, originales, enriquecidos):
        for nivel, claves in [('l1', L1_COLUMNS), ('l2', L2_COLUMNS)]:
            a, b = original.dimensions[nivel], enriquecido.dimensions[nivel]
            for clave in claves:
                inicial, nuevo = a.get('metrics', {}).get(clave), b.get('metrics', {}).get(clave)
                filas.append({'project': nombre, 'metric': clave, 'original': inicial,
                              'enriched': nuevo, 'delta': nuevo - inicial if nuevo is not None and inicial is not None else None,
                              'original_status': a['status'], 'enriched_status': b['status']})
    guardar_evidencia(destino / 'COMPARACION.json', {'status': manifest['status'],
                       'judge': manifest['judge'], 'projects': list(PROYECTOS), 'results': filas})
    etiquetas = dict(zip((*L1_COLUMNS, *L2_COLUMNS), ('Precisión L1', 'Recall L1', 'F1 L1',
        'Completitud L2', 'Fidelidad al SRS L2', 'Racionalidad L2', 'Trazabilidad L2', 'Legibilidad L2', 'ReqCov %')))

    def numero(valor):
        """Conserva la ausencia de evaluación como un dato pendiente."""
        return 'Pendiente' if valor is None else f'{valor:.3f}'

    lineas = ['# Piloto de representación M2T', '', f'Estado: `{manifest["status"]}`.', '',
        'Se comparan el mismo JSON, requisitos, SRS y referencia. Se conservan los componentes, '
        'conectores y etiquetas; se añaden capas y notas tomadas de los datos existentes.', '',
        f'Juez: `{manifest["judge"]["model"]}`; esfuerzo `{manifest["judge"]["reasoning_effort"]}`.', '',
        'La versión original reutiliza los juicios válidos de la línea base. La variante enriquecida '
        'se evalúa con consultas nuevas o con sus propias evidencias vigentes.', '',
        '| Proyecto | Métrica | Original | Enriquecido | Diferencia |', '|---|---|---:|---:|---:|']
    lineas += [f'| {f["project"]} | {etiquetas[f["metric"]]} | {numero(f["original"])} | '
               f'{numero(f["enriched"])} | {numero(f["delta"])} |' for f in filas]
    lineas += ['', '## Reportes y diagramas', '',
        '- [Versión original](original/resultados/INDICE.md).',
        '- [Versión enriquecida](enriquecido/resultados/INDICE.md).',
        '- [Entradas y hashes](MANIFIESTO.json).', '',
        '| Proyecto | SVG original | SVG enriquecido |', '|---|---|---|']
    for nombre, original, enriquecido in zip(PROYECTOS, originales, enriquecidos):
        enlaces = []
        for reporte in (original, enriquecido):
            imagen = reporte.dimensions['render'].get('artifact')
            enlaces.append(f'[Abrir SVG]({Path(os.path.relpath(imagen, destino)).as_posix()})'
                           if imagen else 'No disponible')
        lineas.append(f'| {nombre} | {enlaces[0]} | {enlaces[1]} |')
    lineas += ['', 'Los índices enlazan también a los JSON con las evidencias completas. Las trazas siguen siendo '
        'declaraciones del modelo; comprobar su transcripción y los IDs no demuestra satisfacción.', '',
        '## Interpretación', '',
        'El piloto tiene dos proyectos y un juicio por versión. El alineamiento L1 se obtiene de nuevo '
        'cuando cambia la jerarquía. Las diferencias pueden reflejar la representación y la variación '
        'del juez. No se introducen relaciones para imitar la referencia ni se cambian los criterios '
        'de evaluación. ReqCov alto no implica fidelidad, legibilidad o equivalencia estructural altas.', '']
    (destino / 'COMPARACION.md').write_text('\n'.join(lineas), encoding='utf-8')


def ejecutar_piloto(argv=None):
    """Prepara, verifica y opcionalmente evalúa las dos variantes del piloto."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destino', type=Path, default=DESTINO)
    parser.add_argument('--reporte-base', type=Path, default=REPORTE_BASE)
    parser.add_argument('--evaluar', action='store_true', help='Autoriza nuevas consultas a Codex para la variante enriquecida.')
    parser.add_argument('--codex-bin', type=Path, default=Path('/usr/lib/chatgpt/resources/codex'))
    args = parser.parse_args(argv)
    destino = args.destino.resolve()
    try:
        manifest = preparar_piloto(destino, args.reporte_base)
        comprobar_integridad(destino, manifest)
        config = manifest['judge']
        juez_cache = JudgeSettings(config['model'], 'http://127.0.0.1:1/v1', 'solo-cache',
            control=ControlConsultas(motivo_suspension='La revisión local solo puede reutilizar evidencias válidas.'),
            cache_identity='codex-cli://chatgpt/' + config['reasoning_effort'])
        grupos = {}
        for variante in ('original', 'enriquecido'):
            raiz = destino / variante / 'resultados'
            reports = []
            for nombre in PROYECTOS:
                paths = ProjectPaths('JAVA', nombre, destino / 'entradas/JAVA' / nombre,
                                      destino / variante / 'salidas/JAVA' / nombre)
                print(f'[{variante}/{nombre}] Verificación local.', flush=True)
                report = preparar_reporte_proyecto(paths,
                    l1_judge=juez_cache, l2_judge=juez_cache,
                    evidence_root=raiz / 'proyectos/JAVA' / nombre / 'evidencias_benchmark',
                    formato='plano' if variante == 'original' else 'enriquecido')
                if any(report.dimensions[k]['status'] != 'passed' for k in ('prior', 'requirements', 'grammar', 'fidelity')):
                    raise ValueError(f'{variante}/{nombre}: no pasa el contrato local: {report.fidelity}')
                if variante == 'original' and any(report.dimensions[k]['status'] != 'passed' for k in ('l1', 'l2')):
                    raise ValueError('La evidencia original no es válida; se detiene sin volver a consultar por la línea base.')
                reports.append(report)
            renderer = crear_renderizador(dict(os.environ))
            renderizar_diagramas_validos(reports, renderer, raiz_resultados=raiz)
            guardar_resultados_organizados(reports, raiz / 'general/RESULTADOS_VALIDACION.md', renderer.description, True)
            if any(report.dimensions['render']['status'] != 'passed' for report in reports):
                raise ValueError(f'{variante}: se requiere renderizado válido antes de consultar al juez.')
            grupos[variante] = (reports, renderer.description)
        originales, enriquecidos = grupos['original'][0], grupos['enriquecido'][0]
        manifest['status'] = 'completed' if all(r.dimensions[k]['status'] == 'passed'
            for r in enriquecidos for k in ('l1', 'l2')) else 'local_checks_passed'
        guardar_evidencia(destino / 'MANIFIESTO.json', manifest)
        guardar_comparacion(destino, originales, enriquecidos, manifest)
        if args.evaluar and manifest['status'] != 'completed':
            from .juez_codex import crear_juez_codex
            with crear_juez_codex(config['model'], config['reasoning_effort'], args.codex_bin) as juez:
                for report in enriquecidos:
                    if all(report.dimensions[k]['status'] == 'passed' for k in ('l1', 'l2')):
                        continue
                    paths = report.paths
                    srs = (paths.dataset_dir / 'checked_srs.md').read_text()
                    evidencia = destino / 'enriquecido/resultados/proyectos/JAVA' / paths.name / 'evidencias_benchmark'
                    print(f'[enriquecido/{paths.name}] Evaluación L1.', flush=True)
                    report.dimensions['l1'] = evaluar_l1_jerarquico(report.puml_content,
                        paths.ruta_referencia.read_text(), srs, judge=juez, evidence_root=evidencia)
                    print(f'[enriquecido/{paths.name}] Evaluación L2 y ReqCov.', flush=True)
                    report.dimensions['l2'] = evaluar_l2_semantico(report.puml_content, srs,
                        paths.ruta_requisitos.read_text(), judge=juez, evidence_root=evidencia)
                    guardar_resultados_organizados(enriquecidos,
                        destino / 'enriquecido/resultados/general/RESULTADOS_VALIDACION.md', grupos['enriquecido'][1], True)
                    guardar_comparacion(destino, originales, enriquecidos, manifest)
            manifest['status'] = 'completed' if all(r.dimensions[k]['status'] == 'passed'
                for r in enriquecidos for k in ('l1', 'l2')) else 'incomplete_judgments'
        comprobar_integridad(destino, manifest)
        guardar_evidencia(destino / 'MANIFIESTO.json', manifest)
        guardar_comparacion(destino, originales, enriquecidos, manifest)
        print(f'Piloto {manifest["status"]}. Comparación: {destino / "COMPARACION.md"}', flush=True)
        return 0 if manifest['status'] != 'incomplete_judgments' else 1
    except (OSError, ValueError) as error:
        print(f'Error del piloto: {error}', flush=True)
        return 2


if __name__ == '__main__':
    raise SystemExit(ejecutar_piloto())
