from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


INPUT_NAME = "2_candidato_materializado.json"
VALID_NAME = "3_modelo_validado.json"
ERROR_NAME = "reporte_de_errores_fase3.json"
LANGUAGES = ("JAVA", "Python")


def find_duplicate_ids(identifiers: list[str]) -> list[str]:
    """Devuelve, en orden de primera aparición, los IDs que aparecen más de una vez."""
    return [identifier for identifier, count in Counter(identifiers).items() if count > 1]


def validate_candidate(candidate: Any) -> list[str]:
    errors: list[str] = []

    # Regla 1: estructura principal.
    if not isinstance(candidate, dict):
        return ["El candidato debe ser un objeto JSON con requirements, components y connectors."]

    required_keys = ("requirements", "components", "connectors")
    missing_keys = [key for key in required_keys if key not in candidate]
    if missing_keys:
        errors.append("Faltan las claves principales requeridas: " + ", ".join(missing_keys) + ".")

    # Las verificaciones siguientes solo se ejecutan si las colecciones existen
    requirements = candidate.get("requirements")
    components = candidate.get("components")
    connectors = candidate.get("connectors")

    requirement_ids: set[str] = set()
    requirement_id_list: list[str] = []
    if "requirements" in candidate:
        if not isinstance(requirements, list):
            errors.append("La clave 'requirements' debe contener una lista.")
        else:
            for index, requirement in enumerate(requirements):
                if (not isinstance(requirement, dict) or not isinstance(requirement.get("id"), str)
                        or not requirement["id"].strip()):
                    errors.append(f"El requisito en requirements[{index}] no tiene un id de texto válido.")
                else:
                    requirement_ids.add(requirement["id"])
                    requirement_id_list.append(requirement["id"])

    component_ids: set[str] = set()
    component_id_list: list[str] = []
    traced_requirement_ids: set[str] = set()
    if "components" in candidate:
        if not isinstance(components, list):
            errors.append("La clave 'components' debe contener una lista.")
        else:
            for index, component in enumerate(components):
                if not isinstance(component, dict):
                    errors.append(f"El componente en components[{index}] debe ser un objeto.")
                    continue
                component_id = component.get("id")
                if not isinstance(component_id, str) or not component_id.strip():
                    errors.append(f"El componente en components[{index}] no tiene un id de texto válido.")
                else:
                    component_ids.add(component_id)
                    component_id_list.append(component_id)

                # Regla 2: cada traza debe apuntar a un requisito existente.
                traces = component.get("tracesTo", [])
                if not isinstance(traces, list):
                    errors.append(f"El componente '{component_id or index}' tiene tracesTo que no es una lista.")
                    continue
                for trace_id in traces:
                    if not isinstance(trace_id, str):
                        errors.append(
                            f"El componente '{component_id or index}' tiene en tracesTo un valor que no es texto: {trace_id!r}."
                        )
                        continue
                    if trace_id not in requirement_ids:
                        errors.append(
                            f"El componente '{component_id or index}' referencia el requisito inexistente '{trace_id}' en tracesTo."
                        )
                        continue
                    traced_requirement_ids.add(trace_id)

    if "connectors" in candidate:
        if not isinstance(connectors, list):
            errors.append("La clave 'connectors' debe contener una lista.")
        else:
            # Regla 3: los dos extremos deben ser IDs de componentes existentes.
            for index, connector in enumerate(connectors):
                if not isinstance(connector, dict):
                    errors.append(f"El conector en connectors[{index}] debe ser un objeto.")
                    continue
                source = connector.get("source")
                target = connector.get("target")
                if not isinstance(source, str) or source not in component_ids:
                    errors.append(f"El conector {index} tiene source inexistente: '{source}'.")
                if not isinstance(target, str) or target not in component_ids:
                    errors.append(f"El conector {index} tiene target inexistente: '{target}'.")

    # Regla 4: los IDs de requisitos y de componentes deben ser únicos.
    for duplicate_id in find_duplicate_ids(requirement_id_list):
        errors.append(f"El id de requisito '{duplicate_id}' está duplicado en requirements.")
    for duplicate_id in find_duplicate_ids(component_id_list):
        errors.append(f"El id de componente '{duplicate_id}' está duplicado en components.")

    # Regla 5: cobertura del 100 % sobre R_A. Cada requisito declarado debe
    # aparecer en el tracesTo de al menos un componente.
    if isinstance(requirements, list) and isinstance(components, list):
        if not requirement_id_list:
            errors.append("La lista 'requirements' está vacía; no se puede calcular la cobertura de R_A.")
        for requirement_id in dict.fromkeys(requirement_id_list):
            if requirement_id not in traced_requirement_ids:
                errors.append(
                    f"El requisito '{requirement_id}' no está cubierto: ningún componente lo referencia en tracesTo."
                )

    return errors


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def validar_candidato_contextual(candidate: Any, fuentes: list[dict]) -> list[str]:
    """Exige campos arquitectónicos y compara el catálogo con la entrada congelada."""
    errors = validate_candidate(candidate)
    if not isinstance(candidate, dict):
        return errors
    if not fuentes or any(not isinstance(r, dict) or
            not isinstance(r.get('req_id'), str) or not r['req_id'].strip() or
            not isinstance(r.get('requirement'), str) or not r['requirement'].strip() for r in fuentes):
        return errors + ['El catálogo fuente debe tener req_id y requirement no vacíos.']
    ids_fuente = [r['req_id'] for r in fuentes]
    if len(ids_fuente) != len(set(ids_fuente)):
        return errors + ['El catálogo fuente contiene IDs duplicados.']
    esperados = {r['req_id']: r['requirement'] for r in fuentes}
    requisitos = candidate.get('requirements')
    if isinstance(requisitos, list):
        observados = {r['id']: r.get('description') for r in requisitos
                      if isinstance(r, dict) and isinstance(r.get('id'), str)}
        faltantes, adicionales = sorted(esperados.keys() - observados.keys()), sorted(observados.keys() - esperados.keys())
        if faltantes:
            errors.append('Requisitos omitidos respecto a la entrada: ' + ', '.join(faltantes) + '.')
        if adicionales:
            errors.append('Requisitos añadidos respecto a la entrada: ' + ', '.join(adicionales) + '.')
        for identificador in sorted(esperados.keys() & observados.keys()):
            if observados[identificador] != esperados[identificador]:
                errors.append(f'El texto de {identificador} fue modificado respecto a la entrada.')
    componentes = candidate.get('components')
    if isinstance(componentes, list):
        for indice, componente in enumerate(componentes):
            if not isinstance(componente, dict):
                continue
            for campo in ('name', 'layer', 'responsibility'):
                if not isinstance(componente.get(campo), str) or not componente[campo].strip():
                    errors.append(f'El componente {indice} debe declarar {campo} como texto no vacío.')
            if not isinstance(componente.get('tracesTo'), list) or not componente['tracesTo']:
                errors.append(f'El componente {indice} debe declarar al menos una traza en tracesTo.')
    conectores = candidate.get('connectors')
    if isinstance(conectores, list):
        for indice, conector in enumerate(conectores):
            if isinstance(conector, dict) and (not isinstance(conector.get('type'), str) or not conector['type'].strip()):
                errors.append(f'El conector {indice} debe declarar type como texto no vacío.')
    return errors


def process_project(project_dir: Path, revalidate: bool = False, *, ruta_requisitos: Path | None = None) -> str:
    valid_path = project_dir / VALID_NAME
    error_path = project_dir / ERROR_NAME
    if not revalidate and (valid_path.exists() or error_path.exists()):
        return "ya fue validado; se omite"

    input_path = project_dir / INPUT_NAME
    if not input_path.exists():
        return f"no existe {INPUT_NAME}; se omite"

    try:
        candidate = json.loads(input_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        report = {
            "fase_fallo": "Fase 3 (Validación Determinista)",
            "error_tipo": "Violación de Integridad Referencial",
            "detalles": [f"No se pudo leer el candidato materializado: {error}"],
        }
        write_json(error_path, report)
        valid_path.unlink(missing_ok=True)
        return "rechazado; el archivo JSON no se pudo leer"

    if ruta_requisitos is None:
        errors = validate_candidate(candidate)
    else:
        try:
            fuentes = [json.loads(linea) for linea in ruta_requisitos.read_text(encoding='utf-8-sig').splitlines() if linea.strip()]
            errors = validar_candidato_contextual(candidate, fuentes)
        except (OSError, UnicodeError, ValueError) as error:
            errors = [f'No se pudo verificar el catálogo fuente: {error}']
    if errors:
        report = {
            "fase_fallo": "Fase 3 (Validación Determinista)",
            "error_tipo": "Violación de Integridad (referencial, unicidad o cobertura)",
            "detalles": errors,
        }
        write_json(error_path, report)
        # En modo --revalidar, un modelo aceptado antes puede dejar de serlo.
        valid_path.unlink(missing_ok=True)
        return f"rechazado; {len(errors)} error(es) registrado(s)"

    # Se vuelve a serializar con dos espacios, sin transformar el contenido.
    write_json(valid_path, candidate)
    error_path.unlink(missing_ok=True)
    return "válido; se creó 3_modelo_validado.json"


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida candidatos materializados de la fase 2.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("salidas_evaluacion"),
        help="Carpeta que contiene JAVA y Python (por defecto: salidas_evaluacion).",
    )
    parser.add_argument(
        "--revalidar",
        action="store_true",
        help="Vuelve a validar proyectos ya procesados (útil tras cambiar las reglas).",
    )
    parser.add_argument('--requisitos-root', type=Path,
                        help='Catálogos congelados de entrada en <raíz>/<lenguaje>/<proyecto>/req_final.jsonl. Activa el contrato contextual.')
    args = parser.parse_args()

    root = args.root
    processed = 0
    for language in LANGUAGES:
        language_dir = root / language
        if not language_dir.is_dir():
            print(f"[{language}] No existe la carpeta; se omite.")
            continue
        for project_dir in sorted(path for path in language_dir.iterdir() if path.is_dir()):
            ruta_requisitos = args.requisitos_root / language / project_dir.name / 'req_final.jsonl' if args.requisitos_root else None
            print(f"[{language}/{project_dir.name}] {process_project(project_dir, args.revalidar, ruta_requisitos=ruta_requisitos)}")
            processed += 1

    print(f"Fase 3 terminada. Proyectos revisados: {processed}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
