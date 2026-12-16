"""Verificación independiente del subconjunto de fase4; no es un parser PlantUML general.

La comparación usa texto escapado según el contrato, sin decodificación Unicode.
El orden de declaraciones no tiene significado; las multiplicidades sí.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Any

COMPONENT = re.compile(r'^component "(?P<name>(?:[^"\\]|\\[\\"])*)" as (?P<alias>\w+)$')
CONNECTOR = re.compile(r'^(?P<source>\w+) --> (?P<target>\w+) : (?P<label>.*)$')


def es_alias_valido(value: str) -> bool:
    """Comprueba el formato del alias que genera Fase 4."""
    base, sep, suffix = value.rpartition('_')
    return value.isalnum() or bool(sep and base.isalnum() and suffix.isascii() and suffix.isdigit())


def escapar_texto_plantuml(value: Any) -> str:
    # Especificación independiente del emisor; no se llama fase4.
    """Adapta comillas, barras y saltos de línea al formato de Fase 4."""
    return str(value).replace('\\', '\\\\').replace('"', '\\"').replace('\r', ' ').replace('\n', ' ')


def es_texto_escapado_valido(value: str) -> bool:
    """Comprueba que el texto use los escapes admitidos por el generador."""
    return re.fullmatch(r'(?:[^"\\]|\\[\\"])*', value) is not None


@dataclass
class ParsedPuml:
    components: list[tuple[str, str]] = field(default_factory=list)
    connectors: list[tuple[str, str, str]] = field(default_factory=list)
    errors: list[dict] = field(default_factory=list)
    formato: str = 'plano'
    layers: list[tuple[str, str]] = field(default_factory=list)
    component_layers: list[tuple[str, str]] = field(default_factory=list)
    notes: list[tuple[str, tuple[str, ...]]] = field(default_factory=list)


def analizar_plantuml_generado(text: str, *, formato='plano') -> ParsedPuml:
    """Extrae componentes, conectores y errores del PlantUML generado."""
    if formato == 'enriquecido':
        from .verificacion_enriquecida import analizar_enriquecido
        return analizar_enriquecido(text)
    if formato != 'plano':
        raise ValueError('Formato de proyección desconocido: ' + formato)
    result = ParsedPuml()
    declaration_lines, relation_lines = defaultdict(list), []
    lines = [(n, line) for n, line in enumerate(text.split('\n'), 1) if line]
    def anotar_error(n, message):
        """Añade un error con el número de línea correspondiente."""
        result.errors.append({'line': n, 'message': message, 'diagnosis': 'local_contract'})
    if not lines or lines[0][1] != '@startuml':
        anotar_error(1, 'Se esperaba @startuml al inicio.')
    if not lines or lines[-1][1] != '@enduml':
        anotar_error(lines[-1][0] if lines else 1, 'Se esperaba @enduml al final.')
    for n, line in lines:
        if (n, line) == (lines[0] if lines else None) and line == '@startuml':
            continue
        if (n, line) == lines[-1] and line == '@enduml':
            continue
        component = COMPONENT.fullmatch(line)
        connector = CONNECTOR.fullmatch(line)
        if component and es_alias_valido(component['alias']):
            result.components.append((component['alias'], component['name']))
            declaration_lines[component['alias']].append(n)
        elif (connector and es_alias_valido(connector['source']) and es_alias_valido(connector['target'])
              and es_texto_escapado_valido(connector['label'])):
            result.connectors.append((connector['source'], connector['target'], connector['label']))
            relation_lines.append(n)
        else:
            anotar_error(n, 'Línea fuera del subconjunto del generador: ' + line)
    aliases = Counter(a for a, _ in result.components)
    for alias, count in aliases.items():
        if count > 1:
            anotar_error(declaration_lines[alias][1], f'Alias duplicado: {alias} ({count}).')
    for n, (a, b, _) in zip(relation_lines, result.connectors):
        for endpoint in (a, b):
            if endpoint not in aliases:
                anotar_error(n, f'Extremo no declarado: {endpoint}.')
    return result


def comparar_proyeccion(model: dict, observed: ParsedPuml, *, requisitos_fuente=None, srs=None) -> dict:
    """Compara los componentes y relaciones del JSON con los del PlantUML."""
    aliases, used, bases = {}, set(), defaultdict(list)
    for component in sorted(model['components'], key=lambda c: c['id']):
        identifier = component['id']
        base = ''.join(c for c in identifier if c.isalnum())
        if not base:
            return {'status': 'failed', 'projection_error': f'ID sin alias posible: {identifier}',
                    'parse_errors': observed.errors}
        bases[base].append(identifier)
        alias, suffix = base, 1
        while alias in used:
            alias, suffix = f'{base}_{suffix}', suffix + 1
        aliases[identifier] = alias
        used.add(alias)
    expected_components = Counter((aliases[c['id']], escapar_texto_plantuml(c['name'])) for c in model['components'])
    expected_connectors = Counter()
    for connector in model['connectors']:
        label = next((connector[k] for k in ('type', 'protocol', 'name', 'description')
                      if isinstance(connector.get(k), str) and connector[k].strip()), 'relates_to')
        expected_connectors[(aliases[connector['source']], aliases[connector['target']], escapar_texto_plantuml(label))] += 1
    actual_components, actual_connectors = Counter(observed.components), Counter(observed.connectors)
    def convertir_conteos_en_registros(counter, fields):
        """Convierte los conteos en registros que se pueden guardar como JSON."""
        return [dict(zip(fields, key), count=count) for key, count in sorted(counter.items())]
    name_mismatches = []
    for alias, name in observed.components:
        names = [n for a, n in expected_components if a == alias]
        if names and name not in names:
            name_mismatches.append({'alias': alias, 'expected': names[0], 'observed': name})
    missing = expected_components - actual_components
    unexpected = actual_components - expected_components
    result = {
        'missing_components': convertir_conteos_en_registros(missing, ('alias', 'escaped_name')),
        'unexpected_components': convertir_conteos_en_registros(unexpected, ('alias', 'escaped_name')),
        'component_name_mismatches': name_mismatches,
        'alias_mismatches': [{'id': identifier, 'expected': alias}
                             for identifier, alias in aliases.items()
                             if alias not in {a for a, _ in observed.components}],
        'alias_collisions': [{'base': base, 'ids': ids, 'resolved': {i: aliases[i] for i in ids}}
                             for base, ids in bases.items() if len(ids) > 1],
        'missing_connectors': convertir_conteos_en_registros(expected_connectors - actual_connectors, ('source', 'target', 'escaped_label')),
        'unexpected_connectors': convertir_conteos_en_registros(actual_connectors - expected_connectors, ('source', 'target', 'escaped_label')),
        'model_duplicate_connectors': convertir_conteos_en_registros(Counter({k: v for k, v in expected_connectors.items() if v > 1}),
                                               ('source', 'target', 'escaped_label')),
        'parse_errors': observed.errors,
        'expected_aliases': aliases,
    }
    failures = ('missing_components', 'unexpected_components', 'component_name_mismatches',
                'alias_mismatches', 'missing_connectors', 'unexpected_connectors', 'parse_errors')
    result['status'] = 'failed' if any(result[key] for key in failures) else 'passed'
    if observed.formato == 'enriquecido':
        from .verificacion_enriquecida import comparar_anotaciones
        result['annotations'] = comparar_anotaciones(model, observed, aliases, requisitos_fuente, srs)
        if result['annotations']['status'] != 'passed':
            result['status'] = 'failed'
    return result


def leer_requisitos(text: str) -> list[dict]:
    """Lee los IDs y textos de req_final.jsonl conservando sus valores."""
    import json
    records = []
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    for n, line in enumerate(lines, 1):
        try:
            data = json.loads(line)
        except ValueError as exc:
            raise ValueError(f'req_final.jsonl línea {n}: {exc}') from exc
        if (not isinstance(data, dict) or not isinstance(data.get('req_id'), str)
                or not data['req_id'].strip() or not isinstance(data.get('requirement'), str)):
            raise ValueError(f'req_final.jsonl línea {n}: req_id/requirement inválidos.')
        records.append({'id': data['req_id'], 'description': data['requirement']})
    if len({r['id'] for r in records}) != len(records):
        raise ValueError('IDs duplicados en requisitos de entrada.')
    return records


def comprobar_conservacion_requisitos(prepared: list[dict], model: dict) -> dict:
    """Detecta requisitos omitidos, añadidos o modificados y calcula la cobertura declarada."""
    source = {r['id']: r['description'] for r in prepared}
    candidate = {r['id']: r.get('description') for r in model['requirements']}
    missing, added = sorted(source.keys() - candidate.keys()), sorted(candidate.keys() - source.keys())
    modified = [{'id': k, 'expected': source[k], 'observed': candidate[k]}
                for k in sorted(source.keys() & candidate.keys()) if source[k] != candidate[k]]
    traced = {r for c in model['components'] for r in c.get('tracesTo', [])}
    numerator, denominator = len(candidate.keys() & traced), len(candidate)
    return {'status': 'failed' if missing or added or modified else 'passed',
            'missing_requirements': missing, 'unexpected_requirements': added, 'modified_requirements': modified,
            'input_count': len(source), 'candidate_count': denominator,
            'declared_coverage': {'universe': 'R_A = IDs del candidato (contrato actual F3)',
                                  'numerator': numerator, 'denominator': denominator,
                                  'percent': 100 * numerator / denominator if denominator else None,
                                  'zero_policy': 'undefined (null)'}}
