from __future__ import annotations
import argparse
from contextlib import nullcontext
import csv
import hashlib
from collections import Counter
from dataclasses import asdict
from uuid import uuid4
from fase5.verificacion_m2t import analizar_plantuml_generado, comparar_proyeccion, leer_requisitos, comprobar_conservacion_requisitos
from fase5.motor_plantuml import PlantUmlEngine, estado_no_ejecutado
from fase5.benchmark_adapter import JudgeSettings, evaluar_l1_jerarquico, evaluar_l2_semantico
import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable, Iterable, Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from statistics import mean, median
from typing import Any, Protocol
from zoneinfo import ZoneInfo
from fase3_validacion import validate_candidate as validar_candidato

LANGUAGES = ("JAVA", "Python")
REQUIREMENTS_NAME = "req_final.jsonl"
VALIDATED_MODEL_NAME = "3_modelo_validado.json"
GENERATED_PUML_NAME = "4_codigo_final.puml"
PHASE2_ERROR_NAME = "reporte_de_errores.json"
PHASE3_ERROR_NAME = "reporte_de_errores_fase3.json"
REFERENCE_PUML_PATH = Path("AD") / "ad.puml"
REPORT_NAME = "RESULTADOS_VALIDACION.md"
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET_ROOT = REPOSITORY_ROOT / "R2ABench/Dataset/E-R2A"
DEFAULT_OUTPUT_ROOT = REPOSITORY_ROOT / "salidas_evaluacion"
DEFAULT_REPORT_PATH = Path(__file__).resolve().parent / 'resultados' / 'general' / REPORT_NAME
RENDER_FORMAT = "svg"
RENDER_TIMEOUT_SECONDS = 120
MAX_RENDER_WORKERS = 4

STATUS_OK = "F3 aceptado"
STATUS_REJECTED_PHASE2 = "Rechazado F2"
STATUS_REJECTED_PHASE3 = "Rechazado F3"
STATUS_MISSING_MODEL = "Sin modelo validado"
STATUS_MISSING_PUML = "Sin PUML"
STATUS_INVALID_PUML = "Incumple contrato M2T"
STATUS_RENDER_FAILED = "Error de render"
STATUS_READ_ERROR = "Error de lectura"

RENDER_OK = "ok"
RENDER_FAILED = "error"
RENDER_SKIPPED = "no disponible"

REFERENCE_ELEMENT_KEYWORDS = ("rectangle", "component", "database", "package", "node", "interface")
RELATION_SOLID_DIRECTED = "-->"
RELATION_DASHED_DIRECTED = "..>"
RELATION_SOLID_UNDIRECTED = "--"
RELATION_DASHED_UNDIRECTED = ".."
RELATION_CATEGORIES = (
    RELATION_SOLID_DIRECTED,
    RELATION_DASHED_DIRECTED,
    RELATION_SOLID_UNDIRECTED,
    RELATION_DASHED_UNDIRECTED,
)

MISSING_VALUE = "—"
DIMENSIONS = ('prior', 'requirements', 'grammar', 'fidelity', 'syntax', 'render', 'reference', 'l1', 'l2')
L1_COLUMNS = ('l1_edge_precision', 'l1_edge_recall', 'l1_edge_f1')
L2_COLUMNS = ('l2_completeness_score', 'l2_faithfulness_score', 'l2_architectural_rationality_score',
              'l2_traceability_score', 'l2_readability_score', 'l2_requirement_coverage_percent')


class ArtifactReadError(Exception):
    """Un artefacto del pipeline o del benchmark no se pudo leer o interpretar."""


# Acceso a artefactos
def leer_texto(path: Path) -> str:
    """Lee un archivo UTF-8 e indica su ruta si falla la lectura."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise ArtifactReadError(f"No se pudo leer {path}: {error}") from error


def leer_json(path: Path) -> Any:
    """Lee un archivo y comprueba que su contenido sea JSON."""
    try:
        return json.loads(leer_texto(path))
    except json.JSONDecodeError as error:
        raise ArtifactReadError(f"{path} no contiene JSON válido: {error}") from error


def contar_requisitos_entrada(requirements_text: str) -> int:
    """Cuenta los requisitos válidos del archivo de entrada."""
    try:
        return len(leer_requisitos(requirements_text))
    except ValueError as exc:
        raise ArtifactReadError(str(exc)) from exc


# (a) Verificación estructural del PlantUML generado en la fase 4
@dataclass(frozen=True)
class PumlStructureCheck:
    errors: tuple[str, ...]
    component_count: int
    connector_count: int

    @property
    def es_valido(self) -> bool:
        """Indica si la revisión de la estructura encontró errores."""
        return not self.errors


def detectar_delimitadores_desbalanceados(text: str) -> list[str]:
    """Localiza comillas y llaves que quedaron sin pareja."""
    errors: list[str] = []
    brace_depth = 0
    for number, line in enumerate(text.splitlines(), start=1):
        in_quotes = False
        escapar_texto_plantuml = False
        for character in line:
            if escapar_texto_plantuml:
                escapar_texto_plantuml = False
                continue
            if character == "\\":
                escapar_texto_plantuml = True
                continue
            if character == '"':
                in_quotes = not in_quotes
                continue
            if in_quotes:
                continue
            if character == "{":
                brace_depth += 1
            elif character == "}":
                brace_depth -= 1
            if brace_depth < 0:
                errors.append(f"Línea {number}: '}}' sin '{{' de apertura.")
                brace_depth = 0
        if in_quotes:
            errors.append(f"Línea {number}: comillas sin cerrar.")
    if brace_depth > 0:
        errors.append(f"Hay {brace_depth} '{{' sin cerrar.")
    return errors


def comprobar_plantuml_generado(text: str, *, formato='plano') -> PumlStructureCheck:
    """Reúne los conteos y errores del PlantUML generado."""
    parsed = analizar_plantuml_generado(text, formato=formato)
    return PumlStructureCheck(tuple(f"Línea {e['line']}: {e['message']}" for e in parsed.errors),
                              len(parsed.components), len(parsed.connectors))


# Renderizado opcional con PlantUML (inyectable para pruebas)
@dataclass(frozen=True)
class RenderResult:
    status: str
    detail: str = ""
    evidence: dict = field(default_factory=dict)


class DiagramRenderer(Protocol):
    description: str

    def renderizar(self, puml_path: Path) -> RenderResult:
        """Define la operación que debe ofrecer un renderizador."""
        ...


def ultima_linea_no_vacia(text: str) -> str:
    """Devuelve la última línea que contiene texto."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[-1] if lines else ""


class PlantUmlRenderer:
    def __init__(
        self,
        command: list[str],
        description: str,
        output_format: str = RENDER_FORMAT,
        timeout_seconds: int = RENDER_TIMEOUT_SECONDS,
        runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run,
        file_exists: Callable[[Path], bool] = Path.exists,
    ) -> None:
        """Prepara el motor que comprobará la sintaxis y generará el SVG."""
        self.description = description
        self._command = command
        self._output_format = output_format
        self._timeout_seconds = timeout_seconds
        self._runner = runner
        self._file_exists = file_exists
        self.engine = PlantUmlEngine(command, runner=runner, timeout=timeout_seconds)

    def renderizar(self, puml_path: Path, text: str | None = None, *, evidence_root=None) -> RenderResult:
        """Envía el PlantUML al motor y devuelve el resultado con sus evidencias."""
        nombre_proyecto = f'{puml_path.parent.parent.name}_{puml_path.parent.name}'
        evidence = self.engine.verificar_diagrama(
            leer_texto(puml_path) if text is None else text, nombre_proyecto=nombre_proyecto,
            evidence_root=evidence_root,
        )
        render = evidence['render']
        return RenderResult(RENDER_OK if render['status'] == 'passed' else RENDER_FAILED,
                            render.get('artifact', render.get('cause', '')), evidence)


class UnavailableRenderer:
    state = 'unavailable'
    reason = 'PlantUML no está instalado/configurado.'
    description = "no disponible: verificaciones locales sin motor"

    def renderizar(self, puml_path: Path) -> RenderResult:
        """Indica que PlantUML no está disponible en esta ejecución."""
        return RenderResult(RENDER_SKIPPED, "PlantUML no está disponible.")


def crear_renderizador(
    environment: Mapping[str, str],
    which: Callable[[str], str | None] = shutil.which,
    is_file: Callable[[Path], bool] = Path.is_file,
) -> DiagramRenderer:
    """Busca PlantUML en el sistema o usa el archivo JAR configurado."""
    plantuml_command = which("plantuml")
    if plantuml_command:
        return PlantUmlRenderer([plantuml_command], f"`{plantuml_command}`")

    jar_path = environment.get("PLANTUML_JAR")
    java_command = which("java")
    if jar_path and java_command and is_file(Path(jar_path)):
        command = [java_command, "-Djava.awt.headless=true", "-jar", jar_path]
        return PlantUmlRenderer(command, f"`java -jar {jar_path}`")

    return UnavailableRenderer()


# (b) Métricas del modelo validado en la fase 3
@dataclass(frozen=True)
class ModelMetrics:
    requirement_count: int
    component_count: int
    connector_count: int
    covered_requirement_count: int

    @property
    def porcentaje_cobertura(self) -> float | None:
        """Calcula qué porcentaje de requisitos del modelo aparece en las trazas."""
        if self.requirement_count == 0:
            return None
        return 100.0 * self.covered_requirement_count / self.requirement_count


def como_lista(value: Any) -> list[Any]:
    """Devuelve el valor si es una lista o una lista vacía."""
    return value if isinstance(value, list) else []


def extraer_metricas_modelo(model: Any) -> ModelMetrics:
    """Cuenta los requisitos, componentes, conectores y requisitos trazados del modelo."""
    if not isinstance(model, dict):
        raise ArtifactReadError("El modelo validado no es un objeto JSON.")

    requirements = como_lista(model.get("requirements"))
    components = como_lista(model.get("components"))
    connectors = como_lista(model.get("connectors"))

    requirement_ids = {
        requirement["id"]
        for requirement in requirements
        if isinstance(requirement, dict) and isinstance(requirement.get("id"), str)
    }
    traced_ids = {
        trace_id
        for component in components
        if isinstance(component, dict)
        for trace_id in como_lista(component.get("tracesTo"))
        if isinstance(trace_id, str)
    }
    return ModelMetrics(
        requirement_count=len(requirement_ids),
        component_count=len(components),
        connector_count=len(connectors),
        covered_requirement_count=len(requirement_ids & traced_ids),
    )


# (c) Conteo de elementos y relaciones del Ground Truth (AD/ad.puml)
ELEMENT_LINE = re.compile(r"^(?P<keyword>" + "|".join(REFERENCE_ELEMENT_KEYWORDS) + r")\b", re.IGNORECASE)
_ENDPOINT = r'(?:"[^"]*"|\[[^\]]*\]|[A-Za-z0-9_]+)'
_ARROW = r"<?[-.]+(?:\[[^\]]*\])?(?:up|down|left|right|u|d|l|r)?[-.]*>?"
RELATION_LINE = re.compile(
    rf"^(?P<source>{_ENDPOINT})\s*(?P<arrow>{_ARROW})\s*(?P<target>{_ENDPOINT})\s*(?::.*)?$"
)
ARROW_STYLE = re.compile(r"\[(?P<style>[^\]]*)\]")
MULTILINE_NOTE_START = re.compile(r"^note\b", re.IGNORECASE)
NOTE_END = re.compile(r"^end\s*note$", re.IGNORECASE)
LEGEND_START = re.compile(r"^legend\b", re.IGNORECASE)
LEGEND_END = re.compile(r"^end\s*legend$", re.IGNORECASE)


@dataclass(frozen=True)
class ReferenceMetrics:
    element_counts: dict[str, int]
    relation_counts: dict[str, int]

    @property
    def total_elementos(self) -> int:
        """Suma los elementos de todos los tipos en la referencia."""
        return sum(self.element_counts.values())

    @property
    def total_relaciones(self) -> int:
        """Suma las relaciones de todos los tipos en la referencia."""
        return sum(self.relation_counts.values())


def lineas_relevantes(text: str) -> Iterable[str]:
    """Recorre las líneas de la referencia que aportan a los conteos."""
    in_block_comment = False
    closing_block: re.Pattern[str] | None = None
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if in_block_comment:
            in_block_comment = "'/" not in line
            continue
        if closing_block is not None:
            if closing_block.match(line):
                closing_block = None
            continue
        if not line or line.startswith("'"):
            continue
        if line.startswith("/'"):
            in_block_comment = "'/" not in line[2:]
            continue
        if MULTILINE_NOTE_START.match(line):
            # "note ... : texto" y 'note "texto" as N' ocupan una sola línea.
            if ":" not in line and '"' not in line:
                closing_block = NOTE_END
            continue
        if LEGEND_START.match(line):
            closing_block = LEGEND_END
            continue
        yield line


def clasificar_flecha(arrow: str) -> str:
    """Clasifica una flecha según su dirección y estilo."""
    style_match = ARROW_STYLE.search(arrow)
    style = style_match["style"].lower() if style_match else ""
    shape = ARROW_STYLE.sub("", arrow)
    is_dashed = "." in shape or "dashed" in style or "dotted" in style
    is_directed = ">" in shape or "<" in shape
    if is_directed:
        return RELATION_DASHED_DIRECTED if is_dashed else RELATION_SOLID_DIRECTED
    return RELATION_DASHED_UNDIRECTED if is_dashed else RELATION_SOLID_UNDIRECTED


def analizar_plantuml_referencia(text: str) -> ReferenceMetrics:
    """Cuenta elementos y relaciones por tipo en el diagrama de referencia."""
    element_counts = dict.fromkeys(REFERENCE_ELEMENT_KEYWORDS, 0)
    relation_counts = dict.fromkeys(RELATION_CATEGORIES, 0)
    for line in lineas_relevantes(text):
        element_match = ELEMENT_LINE.match(line)
        if element_match:
            element_counts[element_match["keyword"].lower()] += 1
            continue
        relation_match = RELATION_LINE.match(line)
        if relation_match:
            relation_counts[clasificar_flecha(relation_match["arrow"])] += 1
    return ReferenceMetrics(element_counts, relation_counts)


# --------------------------------------------------------------------------- #
# Ensamblado por proyecto
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class ProjectPaths:
    language: str
    name: str
    dataset_dir: Path
    output_dir: Path

    @property
    def ruta_requisitos(self) -> Path:
        """Devuelve la ubicación de los requisitos originales del proyecto."""
        return self.dataset_dir / REQUIREMENTS_NAME

    @property
    def ruta_referencia(self) -> Path:
        """Devuelve la ubicación del diagrama de referencia."""
        return self.dataset_dir / REFERENCE_PUML_PATH

    @property
    def ruta_modelo(self) -> Path:
        """Devuelve la ubicación del JSON aprobado en Fase 3."""
        return self.output_dir / VALIDATED_MODEL_NAME

    @property
    def ruta_plantuml(self) -> Path:
        """Devuelve la ubicación del PlantUML generado en Fase 4."""
        return self.output_dir / GENERATED_PUML_NAME

    @property
    def ruta_error_fase2(self) -> Path:
        """Devuelve la ubicación del reporte de rechazo de Fase 2."""
        return self.output_dir / PHASE2_ERROR_NAME

    @property
    def ruta_error_fase3(self) -> Path:
        """Devuelve la ubicación del reporte de rechazo de Fase 3."""
        return self.output_dir / PHASE3_ERROR_NAME


@dataclass
class ProjectReport:
    paths: ProjectPaths
    status: str = STATUS_OK
    issues: list[str] = field(default_factory=list)
    input_requirement_count: int | None = None
    model: ModelMetrics | None = None
    puml: PumlStructureCheck | None = None
    render: RenderResult | None = None
    reference: ReferenceMetrics | None = None
    dimensions: dict = field(default_factory=dict)
    fidelity: dict = field(default_factory=lambda: estado_no_ejecutado())
    requirements: dict = field(default_factory=lambda: estado_no_ejecutado())
    hashes: dict = field(default_factory=dict)
    provenance: str = "unverified: sin manifiesto de intento"
    execution_id: str | None = None
    puml_content: str | None = None
    projection_format: str = 'plano'



def descubrir_proyectos(dataset_root: Path, output_root: Path) -> list[ProjectPaths]:
    """Identifica los proyectos a partir de los requisitos del dataset."""
    projects: list[ProjectPaths] = []
    for language in LANGUAGES:
        language_dir = dataset_root / language
        if not language_dir.is_dir():
            continue
        project_dirs = sorted(
            (path for path in language_dir.iterdir() if (path / REQUIREMENTS_NAME).is_file()),
            key=lambda path: path.name.lower(),
        )
        for project_dir in project_dirs:
            projects.append(ProjectPaths(language, project_dir.name, project_dir, output_root / language / project_dir.name))
    return projects


def agregar_metricas_dataset(report: ProjectReport) -> None:
    """Agrega los conteos de requisitos y de la referencia al reporte."""
    paths = report.paths
    try:
        report.input_requirement_count = contar_requisitos_entrada(leer_texto(paths.ruta_requisitos))
    except ArtifactReadError as error:
        report.status = STATUS_READ_ERROR
        report.issues.append(str(error))
    try:
        report.reference = analizar_plantuml_referencia(leer_texto(paths.ruta_referencia))
    except ArtifactReadError as error:
        report.status = STATUS_READ_ERROR
        report.issues.append(str(error))


def leer_detalles_rechazo(error_path: Path) -> list[str]:
    """Recupera las razones del rechazo registradas por una fase anterior."""
    try:
        error_report = leer_json(error_path)
    except ArtifactReadError as error:
        return [str(error)]
    if not isinstance(error_report, dict):
        return [f"{error_path.name} no tiene el formato esperado."]
    details = error_report.get("detalles") or error_report.get("detalle_python") or error_report.get("descripcion")
    if isinstance(details, list):
        return [str(detail) for detail in details]
    return [str(details)] if details else [f"Ver {error_path.name}."]


def buscar_rechazo_previo(paths: ProjectPaths) -> tuple[str, list[str]] | None:
    """Busca reportes de rechazo de Fase 2 y Fase 3."""
    if paths.ruta_error_fase2.exists():
        return STATUS_REJECTED_PHASE2, leer_detalles_rechazo(paths.ruta_error_fase2)
    if paths.ruta_error_fase3.exists():
        return STATUS_REJECTED_PHASE3, leer_detalles_rechazo(paths.ruta_error_fase3)
    return None


def detectar_diferencias_de_conteo(model: ModelMetrics, puml: PumlStructureCheck) -> list[str]:
    """Señala cuando el JSON y el diagrama tienen conteos distintos."""
    issues: list[str] = []
    if model.component_count != puml.component_count:
        issues.append(f"El PUML declara {puml.component_count} componentes y el modelo {model.component_count}.")
    if model.connector_count != puml.connector_count:
        issues.append(f"El PUML declara {puml.connector_count} conectores y el modelo {model.connector_count}.")
    return issues


def preparar_reporte_proyecto(
    paths: ProjectPaths, l1_cache_path: Path | None = None, *,
    l1_judge: JudgeSettings | None = None, l2_judge: JudgeSettings | None = None,
    evidence_root: Path | None = None,
    formato: str = 'plano',
) -> ProjectReport:
    """Verifica los archivos del proyecto y ejecuta las evaluaciones habilitadas."""
    report = ProjectReport(paths, projection_format=formato)
    report.dimensions = {key: estado_no_ejecutado() for key in DIMENSIONS}
    report.dimensions['l1'] = estado_no_ejecutado(reason='L1 requiere --l1-cache-root o --juez-l1.')
    report.dimensions['l2'] = estado_no_ejecutado(reason='L2 requiere --juez-l2 y un juez configurado.')
    inputs = [paths.ruta_requisitos, paths.ruta_referencia, paths.ruta_modelo, paths.ruta_plantuml,
              paths.ruta_error_fase2, paths.ruta_error_fase3]
    srs_path = paths.dataset_dir / 'checked_srs.md'
    if l1_cache_path or l1_judge or l2_judge or formato == 'enriquecido':
        inputs.append(srs_path)
    snapshots = {}
    for path in inputs:
        try:
            data = path.read_bytes()
            report.hashes[str(path)] = hashlib.sha256(data).hexdigest()
            snapshots[path] = data.decode('utf-8')
        except (OSError, UnicodeError) as exc:
            snapshots[path] = None
            if path.exists():
                report.issues.append(f'{path}: {exc}')
    prepared = None
    try:
        if snapshots[paths.ruta_requisitos] is None:
            raise ValueError('No se pudieron leer requisitos de entrada.')
        prepared = leer_requisitos(snapshots[paths.ruta_requisitos])
        report.input_requirement_count = len(prepared)
    except ValueError as exc:
        report.dimensions['requirements'] = {'status': 'failed', 'reason': str(exc)}
        report.issues.append(str(exc))
    reference = snapshots[paths.ruta_referencia]
    report.dimensions['reference'] = {'status': 'passed' if reference is not None else 'unavailable',
                                      'reason': 'Archivo legible; no implica correspondencia.'}
    if reference is not None:
        report.reference = analizar_plantuml_referencia(reference)
    else:
        report.issues.append('Referencia no disponible; comprobaciones locales independientes.')
    rejection_paths = [p for p in (paths.ruta_error_fase2, paths.ruta_error_fase3) if p.exists()]
    if rejection_paths:
        report.status = STATUS_REJECTED_PHASE2 if paths.ruta_error_fase2 in rejection_paths else STATUS_REJECTED_PHASE3
        for level in ('l1', 'l2'):
            report.dimensions[level] = estado_no_ejecutado(reason='Salida excluida por rechazo previo.')
        report.dimensions['prior'] = {'status': 'failed', 'phase2': 'failed' if paths.ruta_error_fase2 in rejection_paths else 'not_run',
                                      'phase3': 'failed' if paths.ruta_error_fase3 in rejection_paths else 'not_run', 'rejection_reports': [str(p) for p in rejection_paths]}
        for path in rejection_paths:
            report.issues.extend(leer_detalles_rechazo(path))
        if paths.ruta_modelo.exists() or paths.ruta_plantuml.exists():
            report.provenance = 'ambiguous: rechazo y artefactos posteriores sin manifiesto de intento'
            report.issues.append(report.provenance)
        if snapshots[paths.ruta_plantuml] is not None:
            report.puml = comprobar_plantuml_generado(snapshots[paths.ruta_plantuml])
            # Inspección histórica solamente, no aprobado en dimensiones actuales.
        return report
    model_text = snapshots[paths.ruta_modelo]
    if model_text is None:
        report.status = STATUS_MISSING_MODEL
        report.dimensions['prior'] = {'status': 'failed', 'reason': 'Sin modelo validado legible.'}
        return report
    try:
        model_data = json.loads(model_text)
        current_errors = validar_candidato(model_data)
        if current_errors:
            report.status = STATUS_REJECTED_PHASE3
            report.dimensions['prior'] = {'status': 'failed', 'phase2': 'not_run', 'phase3': 'failed', 'errors': current_errors}
            report.issues.extend(current_errors)
            return report
        report.model = extraer_metricas_modelo(model_data)
    except (ValueError, ArtifactReadError) as exc:
        report.status = STATUS_READ_ERROR
        report.dimensions['prior'] = {'status': 'failed', 'reason': str(exc)}
        report.issues.append(str(exc))
        return report
    report.dimensions['prior'] = {'status': 'passed', 'phase2': 'not_run (sin acreditación de intento)', 'phase3': 'passed', 'reason': 'Modelo revalidado con reglas F3 actuales; F2 histórico no acreditado.'}
    if prepared is not None:
        report.requirements = comprobar_conservacion_requisitos(prepared, model_data)
        report.dimensions['requirements'] = {'status': report.requirements['status']}
    puml_text = snapshots[paths.ruta_plantuml]
    if puml_text is None:
        report.status = STATUS_MISSING_PUML
        report.dimensions['grammar'] = {'status': 'failed', 'reason': 'Sin PUML legible.'}
        return report
    report.puml_content = puml_text
    parsed = analizar_plantuml_generado(puml_text, formato=formato)
    report.puml = comprobar_plantuml_generado(puml_text, formato=formato)
    report.dimensions['grammar'] = {'status': 'failed' if parsed.errors else 'passed', 'errors': parsed.errors, 'format': formato}
    try:
        fuentes = ([json.loads(linea) for linea in snapshots[paths.ruta_requisitos].splitlines() if linea.strip()]
                   if formato == 'enriquecido' else None)
        report.fidelity = comparar_proyeccion(model_data, parsed, requisitos_fuente=fuentes, srs=snapshots.get(srs_path))
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        report.fidelity = {'status': 'failed', 'projection_error': str(exc)}
    report.dimensions['fidelity'] = {'status': report.fidelity['status']}
    if report.fidelity['status'] == 'failed':
        report.status = STATUS_INVALID_PUML
        report.issues.append('La salida incumple la proyección M2T; ver diferencias de fidelidad.')
    report.issues.extend(report.puml.errors)
    if report.fidelity['status'] == 'passed':
        if l1_cache_path or l1_judge:
            report.dimensions['l1'] = evaluar_l1_jerarquico(
                puml_text, reference, snapshots.get(srs_path), l1_cache_path,
                judge=l1_judge, evidence_root=evidence_root,
            )
        if l2_judge:
            report.dimensions['l2'] = evaluar_l2_semantico(
                puml_text, snapshots.get(srs_path), snapshots[paths.ruta_requisitos],
                judge=l2_judge, evidence_root=evidence_root,
            )
    else:
        for level in ('l1', 'l2'):
            report.dimensions[level] = estado_no_ejecutado(reason='El PlantUML no pasó la verificación de fidelidad M2T.')
    return report


def renderizar_diagramas_validos(
    reports: list[ProjectReport], renderer: DiagramRenderer, max_workers: int = MAX_RENDER_WORKERS,
    *, raiz_resultados: Path | None = None,
) -> None:
    """Ejecuta PlantUML para los diagramas que pasan la revisión de estructura."""
    renderable = [report for report in reports if report.model is not None and report.puml is not None and report.puml.es_valido]
    if isinstance(renderer, UnavailableRenderer):
        for report in renderable:
            for key in ('syntax', 'render'):
                report.dimensions[key] = estado_no_ejecutado(renderer.state, renderer.reason)
        return
    if not renderable:
        return
    def renderizar_proyecto(report):
        """Guarda el SVG en la carpeta del proyecto sin alterar el motor compartido."""
        if isinstance(renderer, PlantUmlRenderer):
            carpeta = (carpeta_proyecto(raiz_resultados, report.paths) / 'evidencias_fase5'
                       if raiz_resultados else None)
            return renderer.renderizar(report.paths.ruta_plantuml, report.puml_content, evidence_root=carpeta)
        return renderer.renderizar(report.paths.ruta_plantuml)

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        results = list(pool.map(renderizar_proyecto, renderable))
    for report, result in zip(renderable, results):
        report.render = result
        if result.evidence:
            report.dimensions['syntax'] = result.evidence['syntax']
            report.dimensions['render'] = result.evidence['render']
        if result.status == RENDER_FAILED:
            report.status = STATUS_RENDER_FAILED
            report.issues.append(f"PlantUML: {result.detail}")


# --------------------------------------------------------------------------- #
# Reporte Markdown
# --------------------------------------------------------------------------- #
def formatear_numero(value: float | int | None, decimals: int = 1) -> str:
    """Da formato a un número o muestra un guion si falta el valor."""
    if value is None:
        return MISSING_VALUE
    if isinstance(value, int):
        return str(value)
    return f"{value:.{decimals}f}"


def formatear_porcentaje(value: float | None) -> str:
    """Da formato a un porcentaje o muestra un guion si falta el valor."""
    return MISSING_VALUE if value is None else f"{value:.1f} %"


def calcular_cociente(numerator: int | None, denominator: int | None) -> float | None:
    """Divide los valores cuando el denominador permite calcular el cociente."""
    if numerator is None or not denominator:
        return None
    return numerator / denominator


def promediar_valores_disponibles(values: Iterable[float | int | None]) -> float | None:
    """Calcula el promedio con los valores disponibles."""
    present = [value for value in values if value is not None]
    return mean(present) if present else None


def celda_estructura(report: ProjectReport) -> str:
    """Resume el estado de la estructura del diagrama en la tabla."""
    if report.puml is None:
        return MISSING_VALUE
    if not report.puml.es_valido or report.status == STATUS_INVALID_PUML:
        return f"No conforme ({len(report.issues)} incidencias)"
    return "Conforme (archivo histórico)" if report.model is None else "Conforme"


def celda_renderizado(report: ProjectReport) -> str:
    """Resume el resultado del renderizado en la tabla."""
    if report.render is None:
        return MISSING_VALUE
    return {
        RENDER_OK: "Satisfactorio",
        RENDER_FAILED: "Fallido",
        RENDER_SKIPPED: "No disponible",
    }[report.render.status]


@dataclass(frozen=True)
class ProjectRow:
    """Valores numéricos de una fila; ``None`` cuando no aplican."""

    input_requirements: int | None
    requirements: int | None
    components: int | None
    connectors: int | None
    coverage: float | None
    reference_elements: int | None
    reference_relations: int | None

    @property
    def componentes_por_elemento_referencia(self) -> float | None:
        """Divide el número de componentes generados entre los elementos de referencia."""
        return calcular_cociente(self.components, self.reference_elements)

    @property
    def conectores_por_relacion_referencia(self) -> float | None:
        """Divide el número de conectores generados entre las relaciones de referencia."""
        return calcular_cociente(self.connectors, self.reference_relations)


def obtener_fila_metricas(report: ProjectReport) -> ProjectRow:
    """Reúne las métricas del proyecto para las tablas del reporte."""
    model = report.model
    reference = report.reference
    return ProjectRow(
        input_requirements=report.input_requirement_count,
        requirements=model.requirement_count if model else None,
        components=model.component_count if model else None,
        connectors=model.connector_count if model else None,
        coverage=model.porcentaje_cobertura if model else None,
        reference_elements=reference.total_elementos if reference else None,
        reference_relations=reference.total_relaciones if reference else None,
    )


def crear_tabla_comparativa(reports: list[ProjectReport]) -> list[str]:
    """Compara los conteos y estados de todos los proyectos."""
    lines = [
        "| # | Lenguaje | Proyecto | Estado operativo | \\|R\\| entrada | \\|R_A\\| | \\|C\\| | \\|K\\| | Cobertura(R_A) "
        "| Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \\|C\\|/Nodos GT | \\|K\\|/Rel. GT |",
        "|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|",
    ]
    rows = [obtener_fila_metricas(report) for report in reports]
    for index, (report, row) in enumerate(zip(reports, rows), start=1):
        lines.append(
            f"| {index} | {report.paths.language} | {report.paths.name} | {report.status} "
            f"| {formatear_numero(row.input_requirements)} | {formatear_numero(row.requirements)} "
            f"| {formatear_numero(row.components)} | {formatear_numero(row.connectors)} | {formatear_porcentaje(row.coverage)} "
            f"| {celda_estructura(report)} | {celda_renderizado(report)} "
            f"| {formatear_numero(row.reference_elements)} | {formatear_numero(row.reference_relations)} "
            f"| {formatear_numero(row.componentes_por_elemento_referencia, 2)} "
            f"| {formatear_numero(row.conectores_por_relacion_referencia, 2)} |"
        )
    lines.append(
        f"| | | **Promedio** | | {formatear_numero(promediar_valores_disponibles(r.input_requirements for r in rows))} "
        f"| {formatear_numero(promediar_valores_disponibles(r.requirements for r in rows))} "
        f"| {formatear_numero(promediar_valores_disponibles(r.components for r in rows))} "
        f"| {formatear_numero(promediar_valores_disponibles(r.connectors for r in rows))} "
        f"| {formatear_porcentaje(promediar_valores_disponibles(r.coverage for r in rows))} | | "
        f"| {formatear_numero(promediar_valores_disponibles(r.reference_elements for r in rows))} "
        f"| {formatear_numero(promediar_valores_disponibles(r.reference_relations for r in rows))} "
        f"| {formatear_numero(promediar_valores_disponibles(r.componentes_por_elemento_referencia for r in rows), 2)} "
        f"| {formatear_numero(promediar_valores_disponibles(r.conectores_por_relacion_referencia for r in rows), 2)} |"
    )
    return lines


def crear_tabla_estadisticas(reports: list[ProjectReport]) -> list[str]:
    """Muestra cuántos valores hay y cómo se distribuyen."""
    rows = [obtener_fila_metricas(report) for report in reports]
    metrics: list[tuple[str, list[float | int | None], int]] = [
        ("\\|R_A\\| (requisitos del modelo)", [r.requirements for r in rows], 1),
        ("\\|C\\| (componentes generados)", [r.components for r in rows], 1),
        ("\\|K\\| (conectores generados)", [r.connectors for r in rows], 1),
        ("Cobertura(R_A) %", [r.coverage for r in rows], 1),
        ("Nodos GT", [r.reference_elements for r in rows], 1),
        ("Relaciones GT", [r.reference_relations for r in rows], 1),
        ("\\|C\\| / Nodos GT", [r.componentes_por_elemento_referencia for r in rows], 2),
        ("\\|K\\| / Relaciones GT", [r.conectores_por_relacion_referencia for r in rows], 2),
    ]
    lines = ["| Métrica | n | Media | Mediana | Mín. | Máx. |", "|---|---:|---:|---:|---:|---:|"]
    for label, values, decimals in metrics:
        present = [float(value) for value in values if value is not None]
        if not present:
            lines.append(f"| {label} | 0 | {MISSING_VALUE} | {MISSING_VALUE} | {MISSING_VALUE} | {MISSING_VALUE} |")
            continue
        lines.append(
            f"| {label} | {len(present)} | {mean(present):.{decimals}f} | {median(present):.{decimals}f} "
            f"| {min(present):.{decimals}f} | {max(present):.{decimals}f} |"
        )
    return lines


def crear_tabla_referencia(reports: list[ProjectReport]) -> list[str]:
    """Desglosa los elementos y relaciones de referencia por tipo."""
    element_headers = " | ".join(f"`{keyword}`" for keyword in REFERENCE_ELEMENT_KEYWORDS)
    relation_headers = " | ".join(f"`{category}`" for category in RELATION_CATEGORIES)
    column_count = len(REFERENCE_ELEMENT_KEYWORDS) + len(RELATION_CATEGORIES) + 2
    lines = [
        f"| Proyecto | {element_headers} | **Nodos** | {relation_headers} | **Relaciones** |",
        "|---|" + "---:|" * column_count,
    ]
    references = [(report.paths.name, report.reference) for report in reports if report.reference is not None]
    for name, reference in references:
        element_cells = " | ".join(str(reference.element_counts[keyword]) for keyword in REFERENCE_ELEMENT_KEYWORDS)
        relation_cells = " | ".join(str(reference.relation_counts[category]) for category in RELATION_CATEGORIES)
        lines.append(
            f"| {name} | {element_cells} | **{reference.total_elementos}** "
            f"| {relation_cells} | **{reference.total_relaciones}** |"
        )
    if references:
        averages = [mean(ref.element_counts[keyword] for _, ref in references) for keyword in REFERENCE_ELEMENT_KEYWORDS]
        averages.append(mean(ref.total_elementos for _, ref in references))
        averages.extend(mean(ref.relation_counts[category] for _, ref in references) for category in RELATION_CATEGORIES)
        averages.append(mean(ref.total_relaciones for _, ref in references))
        lines.append("| **Promedio** | " + " | ".join(f"{value:.1f}" for value in averages) + " |")
    return lines


def crear_seccion_incidencias(reports: list[ProjectReport]) -> list[str]:
    """Lista los problemas encontrados en cada proyecto."""
    with_issues = [report for report in reports if report.issues]
    if not with_issues:
        return ["Ningún proyecto presentó incidencias."]
    lines: list[str] = []
    for report in with_issues:
        lines.append(f"- **{report.paths.language}/{report.paths.name}** ({report.status}):")
        lines.extend(f"  - {issue}" for issue in report.issues)
    return lines


def crear_resumen(reports: list[ProjectReport], renderer_description: str) -> list[str]:
    """Resume los totales de la revisión y el renderizado."""
    total = len(reports)
    validated = sum(1 for report in reports if report.model is not None)
    structurally_valid = sum(1 for report in reports if report.model is not None and report.puml is not None and report.puml.es_valido)
    historical = sum(1 for report in reports if report.model is None and report.puml is not None)
    rendered = sum(1 for report in reports if report.render is not None and report.render.status == RENDER_OK)
    fully_ok = sum(1 for report in reports if all(report.dimensions[k]['status'] == 'passed' for k in ('prior', 'requirements', 'grammar', 'fidelity')))
    full_coverage = sum(1 for report in reports if report.model and report.model.porcentaje_cobertura == 100.0)
    rendered_text = f"{rendered}/{total}" if not isinstance(renderer_description, str) or "no disponible" not in renderer_description else "n/d"
    return [
        f"- Proyectos E-R2A evaluados: **{total}**",
        f"- Modelos aceptados en la fase 3 (`{VALIDATED_MODEL_NAME}`): **{validated}/{total}**",
        f"- Modelos con Cobertura(R_A) = 100 %: **{full_coverage}/{validated}**",
        f"- Salidas elegibles conformes a gramática local: **{structurally_valid}/{total}**",
        f"- Archivos históricos inspeccionados por separado: **{historical}**",
        f"- PlantUML renderizados a {RENDER_FORMAT.upper()}: **{rendered_text}**",
        f"- Proyectos con F3, conservación, gramática y fidelidad aprobados: **{fully_ok}/{total}**",
        f"- Renderizador: {renderer_description}",
    ]


METHODOLOGY_NOTES = [
    "- **\\|R\\| entrada**: registros JSON válidos con req_id/requirement; conservación comparada por ID y texto exactos.",
    "- **\\|R_A\\|**: IDs únicos de requisitos en `3_modelo_validado.json`. Se compara por ID/texto con \\|R\\| entrada.",
    "- **\\|C\\| / \\|K\\|**: componentes y conectores del modelo validado.",
    "- **Cobertura(R_A)** = \\|{r ∈ R_A : ∃ c ∈ C, r ∈ c.tracesTo}\\| / \\|R_A\\| × 100. Es una cobertura "
    "*declarada*: no prueba que el componente satisfaga el requisito.",
    "- **Revisión estructural del contrato local (no sintaxis oficial)**: el formato plano admite `@startuml`/`@enduml`, nombres escapados, `component` y `-->`. "
    "El formato enriquecido añade capas y notas verificadas contra JSON y fuentes del SRS. Ambos comprueban alias, extremos y multiplicidades.",
    "- Esta revisión local no sustituye el L0 completo de R2ABench: sin renderizador no se acredita renderizado.",
    "- Un PUML marcado como **histórico** se revisa como archivo, pero no se acepta ni se incluye en las métricas "
    "de modelos validados si tiene un reporte de rechazo de una fase previa.",
    "- **Render SVG**: procesamiento real con PlantUML; `not_run`/`unavailable` no equivalen a aprobación. Evidencias en JSON.",
    "- **Nodos GT**: declaraciones `" + "`, `".join(REFERENCE_ELEMENT_KEYWORDS) + "` en `AD/ad.puml`. "
    "Incluye contenedores (`package`), así que no equivale a \\|C\\|. Las capas del formato enriquecido se cuentan por separado de los componentes.",
    "- **Relaciones GT**: `-->` sólida dirigida (incluye `->`, `<--`, `-down->`), `..>` punteada dirigida, "
    "`--` sólida no dirigida, `..` punteada no dirigida. Se omiten comentarios, notas y leyendas.",
    "- Los cocientes \\|C\\|/Nodos GT y \\|K\\|/Rel. GT comparan **tamaño**, no correspondencia. "
    "L1 jerárquico y L2 se reportan cuando están configurados y se ejecutan.",
    "- Proyección M2T: alias por ID, nombres escapados y multigrafo dirigido etiquetado; layer, responsibility y tracesTo no se representan visualmente.",
    "- Denominador de cobertura cero: indefinido (null); F3 rechaza requisitos vacíos.",
    "- Los promedios se calculan sobre los proyectos en los que la métrica existe (ver n en la tabla descriptiva).",
]


def crear_reporte_markdown(reports: list[ProjectReport], renderer_description: str, generated_at: datetime) -> str:
    """Reúne las tablas, el resumen y las evidencias en Markdown."""
    sections = [
        f"# Resultados de validación: {len(reports)} {'proyecto' if len(reports) == 1 else 'proyectos'} E-R2A",
        "",
        f"Generado por `fase5_reporte_validacion.py` el {generated_at:%Y-%m-%d %H:%M} (America/Lima).",
        "",
        "## Resumen",
        "",
        *crear_resumen(reports, renderer_description),
        "",
        *crear_seccion_comprobaciones(reports),
        "",
        "## Tabla comparativa",
        "",
        *crear_tabla_comparativa(reports),
        "",
        *crear_tabla_benchmark(reports),
        "",
        "## Estadísticas descriptivas",
        "",
        *crear_tabla_estadisticas(reports),
        "",
        "## Desglose del Ground Truth (`AD/ad.puml`)",
        "",
        *crear_tabla_referencia(reports),
        "",
        "## Incidencias",
        "",
        *crear_seccion_incidencias(reports),
        "",
        "## Definiciones",
        "",
        *METHODOLOGY_NOTES,
        "",
    ]
    return "\n".join(sections)


# Punto de entrada
def leer_argumentos(argv: list[str] | None) -> argparse.Namespace:
    """Define y lee las opciones de la línea de comandos."""
    parser = argparse.ArgumentParser(description="Verifica los PlantUML generados y compara con el Ground Truth E-R2A.")
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET_ROOT, help="Raíz E-R2A de R2ABench.")
    parser.add_argument("--salidas", type=Path, default=DEFAULT_OUTPUT_ROOT, help="Raíz de salidas del pipeline.")
    parser.add_argument("--reporte", type=Path, default=DEFAULT_REPORT_PATH, help="Reporte general; por defecto fase5/resultados/general/RESULTADOS_VALIDACION.md.")
    parser.add_argument("--plantuml-jar", type=Path, help="Ruta a plantuml.jar (alternativa a PLANTUML_JAR).")
    parser.add_argument("--l1-cache-root", type=Path, help="Alineaciones L1 en <raíz>/<lenguaje>/<proyecto>/alignment.json.")
    parser.add_argument("--juez-l1", action="store_true", help="Autoriza consultar al juez configurado si falta una alineación L1 válida.")
    parser.add_argument("--juez-l2", action="store_true", help="Autoriza consultar al juez configurado para L2 y ReqCov.")
    parser.add_argument("--proveedor-juez", choices=('api', 'codex'), default='api', help="Usa una API compatible o Codex CLI con sesión de ChatGPT.")
    parser.add_argument("--modelo-codex", default='gpt-6.2-sol', help="Modelo utilizado por Codex CLI (predeterminado: gpt-6.2-sol).")
    parser.add_argument("--esfuerzo-codex", choices=('low', 'medium', 'high'), default='medium', help="Esfuerzo de razonamiento del juez Codex.")
    parser.add_argument("--codex-bin", type=Path, help="Ruta al ejecutable Codex cuando no está en PATH.")
    parser.add_argument("--proyecto", action="append", metavar="LENGUAJE/NOMBRE", help="Selecciona un proyecto. Se puede repetir.")
    parser.add_argument("--estricto", action="store_true", help="Devuelve 1 ante fallos locales o procedencia ambigua.")
    parser.add_argument("--sin-render", action="store_true", help="No invoca PlantUML; mantiene todas las verificaciones locales.")
    parser.add_argument('--formato', choices=('plano', 'enriquecido'), default='plano',
                        help='Contrato de proyección que se comprobará; el enriquecido verifica también capas y notas.')
    return parser.parse_args(argv)


def _ejecutar_fase5(argv: list[str] | None = None) -> int:
    """Procesa los proyectos seleccionados y guarda sus reportes."""
    args = leer_argumentos(argv)
    environment = dict(os.environ)
    if args.plantuml_jar:
        environment["PLANTUML_JAR"] = str(args.plantuml_jar)
    renderer: DiagramRenderer = UnavailableRenderer() if args.sin_render else crear_renderizador(environment)

    if args.sin_render:
        renderer.state, renderer.reason = 'not_run', 'Deshabilitado mediante --sin-render.'
        renderer.description = 'deshabilitado mediante --sin-render'
    projects = descubrir_proyectos(args.dataset, args.salidas)
    if not projects:
        print(f"No se encontraron proyectos con {REQUIREMENTS_NAME} en {args.dataset}.")
        return 2

    if args.proyecto:
        selected = set(args.proyecto)
        available = {f'{p.language}/{p.name}' for p in projects}
        if selected - available:
            raise ValueError('Proyectos no encontrados: ' + ', '.join(sorted(selected - available)))
        projects = [p for p in projects if f'{p.language}/{p.name}' in selected]

    solicita_juez = args.juez_l1 or args.juez_l2
    benchmark_requested = bool(args.l1_cache_root or solicita_juez)
    raiz_resultados = obtener_raiz_resultados(args.reporte)
    targets = archivos_reporte(args.reporte, benchmark_requested) + [raiz_resultados / 'INDICE.md']
    carpetas_evidencia = []
    for project in projects:
        carpeta = carpeta_proyecto(raiz_resultados, project)
        targets.extend(archivos_reporte(carpeta / REPORT_NAME, benchmark_requested))
        carpetas_evidencia.extend([carpeta / 'evidencias_benchmark', carpeta / 'evidencias_fase5'])
    originals = {p.resolve() for project in projects for p in
                 (project.ruta_modelo, project.ruta_plantuml, project.ruta_error_fase2, project.ruta_error_fase3,
                  project.output_dir / '1_respuesta_llm_candidata.txt', project.output_dir / '2_candidato_materializado.json')}
    if args.l1_cache_root:
        originals.update((args.l1_cache_root / p.language / p.name / 'alignment.json').resolve() for p in projects)
    benchmark_root = REPOSITORY_ROOT / 'R2ABench'
    if any(t.resolve().is_relative_to(args.dataset.resolve()) or t.resolve().is_relative_to(benchmark_root) or t.resolve() in originals for t in targets):
        print('El reporte no puede sobrescribir artefactos fuente ni escribirse dentro del benchmark.')
        return 2
    if len({target.resolve() for target in targets}) != len(targets):
        print('--reporte debe tener extensión distinta de .json (preferentemente .md).')
        return 2
    if any(carpeta.resolve().is_relative_to(root) for carpeta in carpetas_evidencia for root in
           (args.dataset.resolve(), benchmark_root)):
        raise ValueError('Las evidencias deben quedar fuera del benchmark y del dataset.')
    if solicita_juez and args.proveedor_juez == 'codex':
        from fase5.juez_codex import crear_juez_codex
        contexto_juez = crear_juez_codex(args.modelo_codex, args.esfuerzo_codex, args.codex_bin)
    else:
        contexto_juez = nullcontext(JudgeSettings.desde_entorno(environment) if solicita_juez else None)
    reports = []
    with contexto_juez as judge:
        for paths in projects:
            cache = args.l1_cache_root / paths.language / paths.name / 'alignment.json' if args.l1_cache_root else None
            if benchmark_requested:
                print(f'[{paths.language}/{paths.name}] Evaluación de las entradas del proyecto.', flush=True)
            reports.append(preparar_reporte_proyecto(paths, cache, l1_judge=judge if args.juez_l1 else None,
                                                l2_judge=judge if args.juez_l2 else None,
                                                evidence_root=carpeta_proyecto(raiz_resultados, paths) / 'evidencias_benchmark',
                                                formato=args.formato))
    renderizar_diagramas_validos(reports, renderer, raiz_resultados=raiz_resultados)
    guardar_resultados_organizados(reports, args.reporte, renderer.description, benchmark_requested)
    for report in reports:
        print(f"[{report.paths.language}/{report.paths.name}] {report.status}; "
              f"conservación={report.dimensions['requirements']['status']}; "
              f"fidelidad={report.dimensions['fidelity']['status']}; "
              f"L1={report.dimensions['l1']['status']}; L2={report.dimensions['l2']['status']}")
    print(f"Fase 5 terminada. Renderizador: {renderer.description}. Reporte: {args.reporte}")
    return 1 if args.estricto and any(
        r.provenance.startswith('ambiguous') or any(r.dimensions[k]['status'] == 'failed'
        for k in ('prior', 'requirements', 'grammar', 'fidelity', 'syntax', 'render')) for r in reports) else 0


def obtener_raiz_resultados(reporte):
    """Sitúa las carpetas de proyecto junto a general o junto al reporte personalizado."""
    return reporte.parent.parent if reporte.parent.name == 'general' else reporte.parent


def carpeta_proyecto(raiz, paths):
    """Separa proyectos de lenguajes distintos aunque tengan el mismo nombre."""
    return raiz / 'proyectos' / paths.language / paths.name


def archivos_reporte(reporte, incluir_benchmark):
    """Enumera los archivos que se escribirán para comprobar sus destinos."""
    archivos = [reporte, reporte.with_suffix('.json')]
    if incluir_benchmark:
        archivos.append(reporte.with_name(reporte.stem + '_BENCHMARK.csv'))
    return archivos


def guardar_reporte(reports, destino, renderizador, incluir_benchmark, verificacion):
    """Escribe el resumen y el detalle usando el mismo identificador de revisión."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    fecha = datetime.fromisoformat(verificacion['generated_at'])
    destino.write_text(crear_reporte_markdown(reports, renderizador, fecha), encoding='utf-8')
    datos = crear_reporte_json(reports, renderizador)
    datos.update(verificacion)
    destino.with_suffix('.json').write_text(
        json.dumps(datos, ensure_ascii=False, indent=2, default=str) + '\n', encoding='utf-8')
    if incluir_benchmark:
        escribir_csv_benchmark(destino.with_name(destino.stem + '_BENCHMARK.csv'), reports)


def enlaces_reporte(destino, desde, incluir_benchmark):
    """Crea enlaces relativos para que el índice siga funcionando al mover la carpeta."""
    etiquetas = ['Markdown', 'JSON', 'CSV']
    return ' · '.join(f'[{etiqueta}]({Path(os.path.relpath(archivo, desde)).as_posix()})'
                      for etiqueta, archivo in zip(etiquetas, archivos_reporte(destino, incluir_benchmark)))


def guardar_indice_resultados(reports, general, incluir_benchmark):
    """Reúne los accesos al resultado general y a los proyectos de la revisión."""
    raiz = obtener_raiz_resultados(general)
    lineas = ['# Resultados de Fase 5', '',
              'Resumen general: ' + enlaces_reporte(general, raiz, incluir_benchmark), '',
              '| Proyecto | L1 | L2 | Resultado individual |', '|---|---|---|---|']
    for report in reports:
        ruta = carpeta_proyecto(raiz, report.paths) / REPORT_NAME
        lineas.append(f'| {report.paths.language}/{report.paths.name} | '
                      f'{report.dimensions["l1"]["status"]} | {report.dimensions["l2"]["status"]} | '
                      + enlaces_reporte(ruta, raiz, incluir_benchmark) + ' |')
    lineas.extend(['', 'En L1 y L2, `passed` indica que se obtuvo una evaluación válida. '
                   'La calidad se interpreta con las puntuaciones y sus evidencias.', ''])
    (raiz / 'INDICE.md').write_text('\n'.join(lineas), encoding='utf-8')


def guardar_resultados_organizados(reports, general, renderizador, incluir_benchmark):
    """Guarda un consolidado y un reporte por proyecto sin repetir las evaluaciones."""
    raiz = obtener_raiz_resultados(general)
    verificacion = {'verification_id': uuid4().hex,
                    'generated_at': datetime.now(ZoneInfo('America/Lima')).isoformat()}
    guardar_reporte(reports, general, renderizador, incluir_benchmark, verificacion)
    for report in reports:
        guardar_reporte([report], carpeta_proyecto(raiz, report.paths) / REPORT_NAME,
                        renderizador, incluir_benchmark, verificacion)
    guardar_indice_resultados(reports, general, incluir_benchmark)
    with general.open('a', encoding='utf-8') as archivo:
        archivo.write('\n\n## Resultados por proyecto\n\n' +
                      f'[Abrir el índice de resultados]({Path(os.path.relpath(raiz / "INDICE.md", general.parent)).as_posix()}).\n')


def calcular_estadisticas_descriptivas(reports):
    """Calcula estadísticas descriptivas a partir de las métricas disponibles."""
    rows = [obtener_fila_metricas(report) for report in reports]
    keys = ('input_requirements', 'requirements', 'components', 'connectors', 'coverage',
            'reference_elements', 'reference_relations', 'components_per_reference_element',
            'connectors_per_reference_relation')
    atributos = {
        'components_per_reference_element': 'componentes_por_elemento_referencia',
        'connectors_per_reference_relation': 'conectores_por_relacion_referencia',
    }
    result = {}
    for key in keys:
        atributo = atributos.get(key, key)
        values = [value for row in rows if (value := getattr(row, atributo)) is not None]
        result[key] = {'n': len(values), 'mean': mean(values) if values else None,
                       'median': median(values) if values else None,
                       'min': min(values) if values else None, 'max': max(values) if values else None}
    return result


def crear_reporte_json(reports, renderer_description):
    """Prepara los metadatos y resultados de cada proyecto para el JSON."""
    return {'schema_version': 1, 'verification_id': uuid4().hex,
            'generated_at': datetime.now(ZoneInfo('America/Lima')).isoformat(),
            'unit': 'carpeta de proyecto; execution_id desconocido (no equivale a número de intentos)',
            'total_projects': len(reports), 'eligible_projects': sum(r.model is not None for r in reports),
            'states': {key: dict(Counter(r.dimensions[key]['status'] for r in reports)) for key in DIMENSIONS},
            'descriptive_statistics': calcular_estadisticas_descriptivas(reports),
            'renderer': renderer_description, 'projects': [asdict(r) for r in reports],
            'limitations': ['Hashes identifican contenido, no prueban pertenencia al mismo intento.',
                             'L1 mide correspondencia con una referencia. L2 y ReqCov son juicios sobre el PlantUML y el SRS.',
                             'Cobertura declarada no implica satisfacción de requisitos.',
                             'La fidelidad de la proyección no demuestra la satisfacción de requisitos.',
                             'El formato plano omite capas, responsabilidades y trazas. El enriquecido comprueba su transcripción y la existencia de los IDs del SRS, no su corrección semántica.']}


def crear_fila_benchmark(report):
    """Reúne los estados y puntuaciones de L1 y L2 para un proyecto."""
    l1, l2 = (report.dimensions[level] for level in ('l1', 'l2'))
    row = {
        'language': report.paths.language, 'project': report.paths.name,
        'requirements_conservation': report.dimensions['requirements']['status'],
        'l1_status': l1['status'], 'l1_metric_version': l1.get('metric_variant'),
        'l2_status': l2['status'], 'l2_judge_model': l2.get('model'),
        'l2_requirement_coverage_status': l2.get('metrics', {}).get('l2_requirement_coverage_status'),
    }
    for result, keys in ((l1, L1_COLUMNS), (l2, L2_COLUMNS)):
        row.update({key: result.get('metrics', {}).get(key) for key in keys})
    return row


def escribir_csv_benchmark(path, reports):
    """Guarda una fila por proyecto con las métricas del benchmark."""
    rows = [crear_fila_benchmark(report) for report in reports]
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def crear_tabla_benchmark(reports):
    """Presenta las métricas L1, L2 y ReqCov en una tabla Markdown."""
    if all(r.dimensions[k]['status'] == 'not_run' for r in reports for k in ('l1', 'l2')):
        return []
    lines = [
        '## Evaluación R2ABench', '',
        'L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.', '',
        '| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |',
        '|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|',
    ]
    for report in reports:
        row = crear_fila_benchmark(report)
        cells = [f"{row['language']}/{row['project']}", row['l1_status'],
                 *(formatear_numero(row[key], 3) for key in L1_COLUMNS), row['l2_status'],
                 *(formatear_numero(row[key], 1) for key in L2_COLUMNS)]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return lines


def crear_seccion_comprobaciones(reports):
    """Describe cada comprobación y muestra su evidencia por proyecto."""
    keys = DIMENSIONS
    lines = ['Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.',
             'Hashes identifican contenido, no demuestran procedencia común.',
             '', '| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |',
             '|---|---|---|---|---|---|---|---|---|---|']
    for report in reports:
        lines.append('| ' + report.paths.language + '/' + report.paths.name + ' | ' +
                     ' | '.join(report.dimensions[k]['status'] for k in keys) + ' |')
    lines.extend(['', f'Total carpetas: {len(reports)}; elegibles tras F3: {sum(r.model is not None for r in reports)}.'])
    for key in keys:
        counts = Counter(r.dimensions[key]['status'] for r in reports)
        evaluated = counts['passed'] + counts['failed'] + counts['partial']
        lines.append(f'- {key}: passed {counts["passed"]}/{len(reports)} totales; evaluados {evaluated}/{len(reports)}; estados {dict(counts)}.')
    lines.extend(['', '### Diferencias y evidencias por proyecto', ''])
    for report in reports:
        lines.extend([f'#### {report.paths.language}/{report.paths.name}', '',
                      f'Procedencia: {report.provenance}. ID de ejecución: desconocido. Formato: {report.projection_format}.', '', '```json',
                      json.dumps({'fidelity': report.fidelity, 'requirements': report.requirements,
                                  'engine': report.render.evidence if report.render else {
                                      k: report.dimensions[k] for k in ('syntax', 'render')},
                                  'l1': report.dimensions['l1'], 'l2': report.dimensions['l2'], 'hashes': report.hashes}, ensure_ascii=False, indent=2),
                      '```', ''])
    return lines


def ejecutar_fase5(argv=None):
    """Ejecuta la fase y devuelve el código de salida correspondiente."""
    try:
        return _ejecutar_fase5(argv)
    except (OSError, ValueError) as exc:
        print(f'Error de configuración/ejecución F5: {exc}')
        return 2


if __name__ == "__main__":
    raise SystemExit(ejecutar_fase5())
