from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
from typing import Any

INPUT_NAME = "3_modelo_validado.json"
OUTPUT_NAME = "4_codigo_final.puml"
LANGUAGES = ("JAVA", "Python")

def clean_alias(component_id: str) -> str:
    return "".join(character for character in component_id if character.isalnum())

def build_aliases(components: list[dict[str, Any]]) -> dict[str, str]:
    aliases: dict[str, str] = {}
    used_aliases: set[str] = set()

    for component in components:
        component_id = component["id"]
        base_alias = clean_alias(component_id)
        if not base_alias:
            raise ValueError(f"El id de componente '{component_id}' no contiene caracteres alfanuméricos.")

        alias = base_alias
        suffix = 1
        while alias in used_aliases:
            alias = f"{base_alias}_{suffix}"
            suffix += 1

        aliases[component_id] = alias
        used_aliases.add(alias)

    return aliases


def clean_plantuml_text(value: Any) -> str:
    return str(value).replace("\\", "\\\\").replace('"', '\\"').replace("\r", " ").replace("\n", " ")


def connector_label(connector: dict[str, Any]) -> str:
    for key in ("type", "protocol", "name", "description"):
        value = connector.get(key)
        if isinstance(value, str) and value.strip():
            return value
    return "relates_to"


def generate_plantuml(model: dict[str, Any]) -> str:
    components = sorted(model["components"], key=lambda component: component["id"])
    connectors = sorted(
        model["connectors"],
        key=lambda connector: (connector["source"], connector["target"], connector_label(connector)),
    )
    aliases = build_aliases(components)

    lines = ["@startuml\n"]
    for component in components:
        name = clean_plantuml_text(component["name"])
        lines.append(f'component "{name}" as {aliases[component["id"]]}\n')

    for connector in connectors:
        source = aliases[connector["source"]]
        target = aliases[connector["target"]]
        relation_type = clean_plantuml_text(connector_label(connector))
        lines.append(f"{source} --> {target} : {relation_type}\n")

    lines.append("@enduml\n")
    return "".join(lines)


def generar_plantuml_enriquecido(model: dict[str, Any], requisitos_fuente: list[dict]) -> str:
    """Muestra capas, responsabilidades y trazas existentes sin cambiar el grafo."""
    componentes = sorted(model['components'], key=lambda componente: componente['id'])
    aliases = build_aliases(componentes)
    fuentes = {registro['req_id']: registro for registro in requisitos_fuente}
    if len(fuentes) != len(requisitos_fuente):
        raise ValueError('Los requisitos fuente deben tener identificadores únicos.')
    for componente in componentes:
        for campo in ('layer', 'responsibility'):
            if not isinstance(componente.get(campo), str) or not componente[campo].strip():
                raise ValueError(f'{componente["id"]}: falta {campo} para el formato enriquecido.')
        if not componente.get('tracesTo'):
            raise ValueError(f'{componente["id"]}: faltan las trazas declaradas.')
    capas = sorted({componente['layer'] for componente in componentes})
    usados, aliases_capas = set(aliases.values()), {}
    numero = 1
    for capa in capas:
        while f'CAPA_{numero}' in usados:
            numero += 1
        aliases_capas[capa] = f'CAPA_{numero}'
        usados.add(aliases_capas[capa])
        numero += 1
    lineas = ['@startuml\n', "' formato: m2t-enriquecido-v1\n"]
    for capa in capas:
        lineas.append(f'package "{clean_plantuml_text(capa)}" as {aliases_capas[capa]} {{\n')
        for componente in componentes:
            if componente['layer'] == capa:
                lineas.append(f'component "{clean_plantuml_text(componente["name"])}" as {aliases[componente["id"]]}\n')
        lineas.append('}\n')
    conectores = sorted(model['connectors'], key=lambda c: (c['source'], c['target'], connector_label(c)))
    for conector in conectores:
        lineas.append(f'{aliases[conector["source"]]} --> {aliases[conector["target"]]} : {clean_plantuml_text(connector_label(conector))}\n')
    for componente in componentes:
        lineas.append(f'note right of {aliases[componente["id"]]}\n')
        lineas.append('Responsabilidad declarada: ' + clean_plantuml_text(componente['responsibility']) + '\n')
        for requisito in sorted(componente['tracesTo']):
            if requisito not in fuentes or not re.fullmatch(r'[A-Za-z0-9_.-]+', requisito):
                raise ValueError(f'Requisito fuente desconocido o inválido: {requisito!r}')
            procedencia = fuentes[requisito].get('source')
            ids = procedencia.get('ids') if isinstance(procedencia, dict) else None
            if (not isinstance(ids, list) or
                    any(not isinstance(valor, str) or not re.fullmatch(r'[A-Za-z0-9_.-]+', valor) for valor in ids)):
                raise ValueError(f'{requisito}: faltan referencias válidas al SRS.')
            origen = ", ".join(sorted(set(ids))) if ids else "sin identificador de origen en el catálogo"
            lineas.append(f'Traza declarada: {requisito}; fuentes del requisito: {origen}\n')
        lineas.append('end note\n')
    lineas.append('@enduml\n')
    return ''.join(lineas)


def process_project(project_dir: Path, *, ruta_requisitos: Path | None = None) -> str:
    output_path = project_dir / OUTPUT_NAME
    if output_path.exists():
        return "ya fue transformado, se omite"

    input_path = project_dir / INPUT_NAME
    if not input_path.exists():
        return f"no existe {INPUT_NAME}; se omite"

    try:
        model = json.loads(input_path.read_text(encoding="utf-8"))
        if not isinstance(model, dict):
            raise ValueError("El modelo validado debe ser un objeto JSON.")
        if ruta_requisitos is None:
            plantuml = generate_plantuml(model)
        else:
            fuentes = [json.loads(linea) for linea in ruta_requisitos.read_text(encoding='utf-8-sig').splitlines() if linea.strip()]
            plantuml = generar_plantuml_enriquecido(model, fuentes)
        output_path.write_text(plantuml, encoding="utf-8", newline="")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        return f"error de transformación: {error}"

    return "transformado; se creó 4_codigo_final.puml"


def main() -> int:
    parser = argparse.ArgumentParser(description="Transforma modelos validados de fase 3 a PlantUML.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("salidas_evaluacion"),
        help="Carpeta que contiene JAVA y Python (por defecto: salidas_evaluacion).",
    )
    parser.add_argument('--requisitos-root', type=Path,
                        help='Catálogos fuente por lenguaje/proyecto. Activa la representación enriquecida del piloto.')
    args = parser.parse_args()

    processed = 0
    for language in LANGUAGES:
        language_dir = args.root / language
        if not language_dir.is_dir():
            print(f"[{language}] No existe la carpeta; se omite.")
            continue
        for project_dir in sorted(path for path in language_dir.iterdir() if path.is_dir()):
            ruta_requisitos = args.requisitos_root / language / project_dir.name / 'req_final.jsonl' if args.requisitos_root else None
            print(f"[{language}/{project_dir.name}] {process_project(project_dir, ruta_requisitos=ruta_requisitos)}")
            processed += 1

    print(f"Fase 4 terminada. Proyectos revisados: {processed}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
