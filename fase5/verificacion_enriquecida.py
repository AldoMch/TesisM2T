"""Verifica el contrato enriquecido independientemente del emisor de Fase 4."""
from collections import Counter
import re

from .verificacion_m2t import (ParsedPuml, COMPONENT, CONNECTOR, es_alias_valido,
                               es_texto_escapado_valido, escapar_texto_plantuml)

CAPA = re.compile(r'^package "(?P<name>(?:[^"\\]|\\[\\"])*)" as (?P<alias>\w+) \{$')
NOTA = re.compile(r'^note right of (?P<alias>\w+)$')


def analizar_enriquecido(texto):
    """Extrae el grafo y las anotaciones; rechaza bloques ajenos al contrato."""
    resultado = ParsedPuml(formato='enriquecido')
    lineas = texto.split('\n')
    if lineas and lineas[-1] == '':
        lineas.pop()

    def error(numero, mensaje):
        """Registra un incumplimiento del formato con su posición."""
        resultado.errors.append({'line': numero, 'message': mensaje, 'diagnosis': 'local_contract'})

    if len(lineas) < 3 or lineas[:2] != ['@startuml', "' formato: m2t-enriquecido-v1"] or lineas[-1:] != ['@enduml']:
        error(1, 'Faltan los delimitadores o la versión del contrato enriquecido.')
        return resultado
    capa_actual, nota_actual, contenido_nota = None, None, []
    for numero, linea in enumerate(lineas[2:-1], 3):
        if nota_actual is not None:
            if linea == 'end note':
                resultado.notes.append((nota_actual, tuple(contenido_nota)))
                nota_actual, contenido_nota = None, []
            else:
                contenido_nota.append(linea)
            continue
        capa, componente = CAPA.fullmatch(linea), COMPONENT.fullmatch(linea)
        conector, nota = CONNECTOR.fullmatch(linea), NOTA.fullmatch(linea)
        if capa and capa_actual is None:
            capa_actual = capa['alias']
            resultado.layers.append((capa['alias'], capa['name']))
        elif linea == '}' and capa_actual is not None:
            capa_actual = None
        elif componente and capa_actual is not None and es_alias_valido(componente['alias']):
            resultado.components.append((componente['alias'], componente['name']))
            resultado.component_layers.append((componente['alias'], capa_actual))
        elif conector and capa_actual is None and all(es_alias_valido(conector[campo]) for campo in ('source', 'target')) and es_texto_escapado_valido(conector['label']):
            resultado.connectors.append((conector['source'], conector['target'], conector['label']))
        elif nota and capa_actual is None and es_alias_valido(nota['alias']):
            nota_actual = nota['alias']
        else:
            error(numero, 'Línea fuera del contrato enriquecido: ' + linea)
    if capa_actual is not None or nota_actual is not None:
        error(len(lineas), 'Bloque de capa o nota sin cerrar.')
    aliases = Counter(alias for alias, _ in resultado.components)
    alias_capas = [alias for alias, _ in resultado.layers]
    if any(cantidad != 1 for cantidad in aliases.values()):
        error(1, 'Alias de componente duplicado.')
    if len(set(alias_capas)) != len(alias_capas) or set(alias_capas) & set(aliases):
        error(1, 'Alias de capa duplicado o compartido con un componente.')
    if any(a not in aliases or b not in aliases for a, b, _ in resultado.connectors):
        error(1, 'Conector con un extremo no declarado.')
    if any(alias not in aliases for alias, _ in resultado.notes):
        error(1, 'Nota asociada a un componente inexistente.')
    return resultado


def comparar_anotaciones(modelo, observado, aliases, requisitos_fuente, srs):
    """Contrasta capas, responsabilidades y referencias con los datos originales."""
    if requisitos_fuente is None or not srs:
        return {'status': 'failed', 'reason': 'El contrato enriquecido requiere requisitos fuente y SRS.'}
    fuentes = {registro['req_id']: registro for registro in requisitos_fuente}
    if len(fuentes) != len(requisitos_fuente):
        return {'status': 'failed', 'reason': 'Requisitos fuente duplicados.'}
    componentes = modelo['components']
    if any(not isinstance(c.get(campo), str) or not c[campo].strip()
           for c in componentes for campo in ('layer', 'responsibility')):
        return {'status': 'failed', 'reason': 'Faltan capas o responsabilidades en el modelo.'}
    capas, usados, numero = {}, set(aliases.values()), 1
    for nombre in sorted({c['layer'] for c in componentes}):
        while f'CAPA_{numero}' in usados:
            numero += 1
        capas[nombre] = f'CAPA_{numero}'
        usados.add(capas[nombre])
        numero += 1
    notas, errores_fuente = [], []
    for componente in componentes:
        contenido = ['Responsabilidad declarada: ' + escapar_texto_plantuml(componente['responsibility'])]
        if not componente.get('tracesTo'):
            errores_fuente.append(f'{componente["id"]}: faltan trazas.')
        for requisito in sorted(componente.get('tracesTo', [])):
            registro = fuentes.get(requisito, {})
            procedencia = registro.get('source')
            ids = procedencia.get('ids') if isinstance(procedencia, dict) else None
            if not re.fullmatch(r'[A-Za-z0-9_.-]+', requisito) or not isinstance(ids, list):
                errores_fuente.append(f'{requisito}: fuentes no verificables.')
                continue
            if any(not isinstance(valor, str) or not re.fullmatch(r'[A-Za-z0-9_.-]+', valor) for valor in ids):
                errores_fuente.append(f'{requisito}: identificadores del SRS inválidos.')
                continue
            for identificador in ids:
                if not re.search(r'(?<![A-Za-z0-9_-])' + re.escape(identificador) + r'(?![A-Za-z0-9_-])', srs):
                    errores_fuente.append(f'{requisito}: {identificador} no existe en el SRS.')
            origen = ", ".join(sorted(set(ids))) if ids else "sin identificador de origen en el catálogo"
            contenido.append(f'Traza declarada: {requisito}; fuentes del requisito: {origen}')
        notas.append((aliases[componente['id']], tuple(contenido)))
    diferencias = {
        'layers_match': Counter((alias, escapar_texto_plantuml(nombre)) for nombre, alias in capas.items()) == Counter(observado.layers),
        'component_layers_match': Counter((aliases[c['id']], capas[c['layer']]) for c in componentes) == Counter(observado.component_layers),
        'responsibilities_and_traces_match': Counter(notas) == Counter(observado.notes),
        'source_errors': errores_fuente,
    }
    diferencias['status'] = 'passed' if all(diferencias[k] for k in (
        'layers_match', 'component_layers_match', 'responsibilities_and_traces_match')) and not errores_fuente else 'failed'
    return diferencias
