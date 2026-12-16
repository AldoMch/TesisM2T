"""Aplica los protocolos de R2ABench a los artefactos de Tesis M2T."""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
from urllib.parse import urlsplit

from fase5.motor_plantuml import estado_no_ejecutado


@dataclass
class ControlConsultas:
    motivo_suspension: str = ''
    reintentos: int = 2

    def ejecutar_consulta(self, operacion):
        """Reintenta fallos temporales y suspende el lote si el proveedor limita la cuota."""
        if self.motivo_suspension:
            raise RuntimeError(self.motivo_suspension)
        for intento in range(self.reintentos + 1):
            try:
                resultado = operacion()
            except (OSError, RuntimeError, ValueError) as error:
                self.registrar_cuota(str(error))
                if intento == self.reintentos or not self.es_error_temporal(str(error)):
                    raise
            else:
                if not isinstance(resultado, dict):
                    return resultado
                errores = [resultado.get(campo) for campo in ('l2_error', 'l2_requirement_coverage_error')]
                self.registrar_cuota(' '.join(str(error) for error in errores if error))
                # Se repite L2 completo solo si ambas consultas fallaron temporalmente.
                if (intento == self.reintentos or self.motivo_suspension
                        or not all(error and self.es_error_temporal(str(error)) for error in errores)):
                    return resultado
            espera = 5 * 2 ** intento
            print(f'El proveedor informó un fallo temporal. Reintento en {espera} segundos.', flush=True)
            time.sleep(espera)

    def registrar_cuota(self, mensaje):
        """Evita nuevas consultas del lote después de recibir un error de cuota."""
        if re.search(r'\b429\b', mensaje):
            self.motivo_suspension = (
                'Consultas suspendidas tras un HTTP 429 del proveedor. '
                'Comprueba la cuota y vuelve a ejecutar cuando esté disponible.'
            )

    def es_error_temporal(self, mensaje):
        """Reconoce los errores de servicio que admiten un reintento limitado."""
        return bool(re.search(r'(?:HTTP\s+|failed:\s*)(?:502|503|504)\b', mensaje))


@dataclass(frozen=True)
class JudgeSettings:
    model: str
    base_url: str
    api_key: str = field(repr=False)
    control: ControlConsultas = field(default_factory=ControlConsultas, repr=False, compare=False)
    cache_identity: str = ''
    metadata: dict = field(default_factory=dict, compare=False)

    @classmethod
    def desde_entorno(cls, environment):
        """Lee y verifica la configuración del juez desde el entorno."""
        names = ('OPENAI_MODEL', 'OPENAI_BASE_URL', 'OPENAI_API_KEY')
        values = [environment.get(name, '').strip() for name in names]
        missing = [name for name, value in zip(names, values) if not value]
        if missing:
            raise ValueError('Configura el juez: faltan ' + ', '.join(missing))
        address = urlsplit(values[1])
        if (address.scheme not in {'http', 'https'} or not address.hostname
                or address.username or address.password or address.query or address.fragment):
            raise ValueError('OPENAI_BASE_URL debe ser una URL base HTTP(S) sin credenciales ni parámetros.')
        return cls(values[0], values[1].rstrip('/'), values[2])

    def ruta_cache(self, root, level, *inputs):
        """Calcula la ruta de la evidencia según el juez y las entradas."""
        key = json.dumps([self.model, self.cache_identity or self.base_url, *inputs], ensure_ascii=False)
        digest = hashlib.sha256(key.encode('utf-8')).hexdigest()
        return root / f'{level}-{digest}.json'

    def ocultar_credencial(self, value):
        """Oculta la clave si aparece en un mensaje de error."""
        return str(value).replace(self.api_key, '[credencial]')


def guardar_evidencia(path, data):
    """Guarda el JSON de evidencia mediante un reemplazo atómico."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.close()
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def evaluar_l1_jerarquico(predicted, reference, srs, cache_path=None, *, judge=None, evidence_root=None):
    """Alinea el diagrama con la referencia y calcula las métricas de relaciones."""
    if cache_path is None and judge is None:
        return estado_no_ejecutado(reason='L1 requiere --l1-cache-root o --juez-l1.')
    if not reference or not srs:
        return estado_no_ejecutado(reason='L1 requiere AD/ad.puml y checked_srs.md legibles.')

    try:
        from R2ABench.evaluation_script.l1_hierarchy import evaluate_hierarchy
        from R2ABench.evaluation_script.l1_structural import (
            L1AlignmentConfig, L1AlignmentError, _resolve_alignment_data,
        )
        from R2ABench.evaluation_script.plantuml_parser import PlantUMLParser
    except ImportError as exc:
        return estado_no_ejecutado('failed', f'L1 no está disponible: {exc}')

    parser = PlantUMLParser()
    gt, pred = parser.parse(reference), parser.parse(predicted)
    if gt.parse_errors or pred.parse_errors:
        return estado_no_ejecutado('failed', 'R2ABench no pudo extraer los grafos: ' + ' | '.join(gt.parse_errors + pred.parse_errors))

    automatic_cache = judge.ruta_cache(evidence_root, 'l1', predicted, reference, srs) if judge else None
    candidates = [(cache_path, L1AlignmentConfig())]
    if judge:
        candidates.append((automatic_cache, L1AlignmentConfig(model=judge.model)))
    alignment = None
    errors = []
    for path, config in candidates:
        if path and path.is_file():
            try:
                alignment, _, _ = _resolve_alignment_data(
                    requirements_text=srs, gt=gt, pred=pred, config=config, cache_path=path,
                )
            except (L1AlignmentError, OSError, ValueError, TypeError, AttributeError) as exc:
                errors.append(str(exc))
            else:
                source, artifact = 'cache', path
                break
    if alignment is None:
        if judge is None:
            reason = 'No hay una caché L1 válida para estas entradas.'
            return estado_no_ejecutado(reason=' '.join([reason, *errors]))
        if judge.control.motivo_suspension:
            return estado_no_ejecutado(reason=judge.control.motivo_suspension)
        try:
            alignment, source, _ = judge.control.ejecutar_consulta(lambda: _resolve_alignment_data(
                requirements_text=srs, gt=gt, pred=pred, cache_path=None,
                config=L1AlignmentConfig(enabled=True, model=judge.model,
                                         base_url=judge.base_url, api_key=judge.api_key),
            ))
            if judge.metadata:
                alignment.setdefault('_provenance', {})['judge'] = judge.metadata
            artifact = automatic_cache
            guardar_evidencia(artifact, alignment)
        except (L1AlignmentError, OSError, ValueError, TypeError, AttributeError, KeyError, IndexError) as exc:
            return estado_no_ejecutado('failed', judge.ocultar_credencial(exc))

    metrics, edges = evaluate_hierarchy(gt, pred, alignment)
    return {
        'status': 'passed', 'metric_variant': metrics['l1_metric_version'],
        'metrics': metrics, 'edge_audit': edges,
        'alignment_source': source, 'alignment_file': str(artifact.resolve()),
        'alignment_provenance': alignment.get('_provenance', {}),
        'alignment_data_sha256': hashlib.sha256(json.dumps(alignment, sort_keys=True,
                                                    ensure_ascii=False).encode('utf-8')).hexdigest(),
    }


def evaluar_l2_semantico(predicted, srs, curated_requirements, *, judge=None, evidence_root=None):
    """Ejecuta la rúbrica L2 y registra los resultados de cobertura ReqCov."""
    if judge is None:
        return estado_no_ejecutado(reason='L2 requiere --juez-l2 y un juez configurado.')
    if not srs:
        return estado_no_ejecutado(reason='L2 requiere checked_srs.md legible.')

    try:
        from R2ABench.evaluation_script.l2_semantic import L2JudgeConfig, evaluate_l2, l2_resume_is_current
    except ImportError as exc:
        return estado_no_ejecutado('failed', f'L2 no está disponible: {exc}')

    config = L2JudgeConfig(enabled=True, model=judge.model, base_url=judge.base_url, api_key=judge.api_key)
    # El puerto temporal del adaptador CLI no cambia la identidad del juez.
    config_firma = replace(config, base_url=judge.cache_identity or judge.base_url)
    artifact = judge.ruta_cache(evidence_root, 'l2', predicted, srs, curated_requirements)
    with TemporaryDirectory(prefix='tesis-l2-') as directory:
        req_path = None
        if curated_requirements is not None:
            req_path = Path(directory) / 'req_final.jsonl'
            req_path.write_text(curated_requirements, encoding='utf-8', newline='')
        try:
            cached = json.loads(artifact.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            cached = None
        if isinstance(cached, dict) and l2_resume_is_current(cached, srs, predicted, config_firma, req_path):
            metrics, source = cached, 'cache'
        else:
            if judge.control.motivo_suspension:
                return estado_no_ejecutado(reason=judge.control.motivo_suspension)
            metrics = judge.control.ejecutar_consulta(
                lambda: evaluate_l2(srs, predicted, config, reqcov_requirements_path=req_path)
            )
            if judge.cache_identity and metrics.get('l2_input_signature'):
                from R2ABench.evaluation_script.l2_semantic import _input_signature
                from R2ABench.evaluation_script.reqcov import load_curated_requirements
                metrics['l2_input_signature'] = _input_signature(
                    srs, predicted, load_curated_requirements(req_path), config_firma)
            if judge.metadata:
                metrics['judge_metadata'] = judge.metadata
            for key in ('l2_error', 'l2_requirement_coverage_error'):
                if metrics.get(key):
                    metrics[key] = judge.ocultar_credencial(metrics[key])
            guardar_evidencia(artifact, metrics)
            source = 'judge'
    status = {'completed': 'passed', 'completed_with_reqcov_error': 'partial'}.get(metrics['l2_status'], 'failed')
    return {'status': status, 'model': judge.model, 'source': source,
            'evidence_file': str(artifact.resolve()), 'metrics': metrics}
