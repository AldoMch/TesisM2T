"""Evidencias del motor real; cada intento usa un directorio nuevo, nunca el dataset."""
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import tempfile
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def estado_no_ejecutado(status='not_run', reason='No solicitado'):
    """Registra el estado y la razón de una comprobación omitida o fallida."""
    return {'status': status, 'reason': reason}


def clasificar_diagnostico(text: str) -> str:
    """Identifica la causa probable de un error de la herramienta."""
    value = text.lower()
    if any(t in value for t in ('permission denied', 'access denied')):
        return 'permissions'
    if any(t in value for t in ('graphviz', 'cannot find', 'not found', 'no such file', 'unable to access jarfile')):
        return 'missing_dependency'
    if any(t in value for t in ('headless', 'outofmemory', 'exception in thread', 'could not create')):
        return 'environment'
    if re.search(r'syntax\s+error|error\s+line\s+\d+', value):
        return 'syntax'
    return 'undetermined'


class PlantUmlEngine:
    def __init__(self, command, runner=subprocess.run, timeout=120, evidence_root=None):
        """Configura el comando y consulta la versión y opciones de PlantUML."""
        self.command = list(command)
        self.runner = runner
        self.timeout = timeout
        self.evidence_root = Path(evidence_root) if evidence_root else None
        self.version = self.ejecutar_comando(['-version'], inspect_diagnostics=False)
        self.help = self.ejecutar_comando(['-help'], inspect_diagnostics=False)

    def ejecutar_comando(self, arguments, *, inspect_diagnostics=True):
        """Ejecuta PlantUML y registra la salida, los errores y la duración."""
        command = self.command + arguments
        start = time.monotonic()
        result = {'command': command, 'returncode': None, 'stdout': '', 'stderr': '',
                  'timeout_seconds': self.timeout, 'timed_out': False,
                  'environment_overrides': {'DISPLAY': ''}}
        try:
            completed = self.runner(command, capture_output=True, text=True, encoding='utf-8',
                                    errors='replace', timeout=self.timeout, check=False,
                                    env={**os.environ, 'DISPLAY': ''})
            result.update(returncode=completed.returncode, stdout=completed.stdout or '', stderr=completed.stderr or '')
            # La ayuda/versión describe opciones y dependencias; ese texto no es un diagnóstico del diagrama.
            diagnosis = (clasificar_diagnostico(result['stdout'] + '\n' + result['stderr'])
                         if inspect_diagnostics or completed.returncode != 0 else 'undetermined')
            result['status'] = 'passed' if completed.returncode == 0 and diagnosis == 'undetermined' else 'failed'
            result['cause'] = None if result['status'] == 'passed' else diagnosis
        except subprocess.TimeoutExpired as exc:
            def decodificar_salida(value):
                """Convierte en texto la salida parcial de un proceso interrumpido."""
                return value.decode('utf-8', errors='replace') if isinstance(value, bytes) else value or ''
            result.update(status='failed', cause='timeout', timed_out=True,
                          stdout=decodificar_salida(exc.stdout), stderr=decodificar_salida(exc.stderr))
        except OSError as exc:
            result.update(status='failed', cause='permissions' if isinstance(exc, PermissionError) else 'environment',
                          stderr=str(exc))
        result['duration_seconds'] = time.monotonic() - start
        return result

    def verificar_diagrama(self, text, *, nombre_proyecto='diagrama', evidence_root=None):
        """Comprueba la sintaxis disponible y genera un SVG en una carpeta temporal."""
        result = {'version': self.version, 'capabilities': self.help,
                  'syntax': estado_no_ejecutado(reason='La ayuda no anuncia -checkonly.'), 'render': estado_no_ejecutado()}
        try:
            # TemporaryDirectory garantiza que ningún SVG de un intento anterior sea elegible.
            with tempfile.TemporaryDirectory(prefix='tesis_m2t_') as directory:
                source = Path(directory) / 'candidate.puml'
                source.write_text(text, encoding='utf-8', newline='')
                help_text = self.help['stdout'] + self.help['stderr']
                if self.help['status'] == 'passed' and re.search(r'(?<!\S)-checkonly\b', help_text):
                    result['syntax'] = self.ejecutar_comando(['-charset', 'UTF-8', '-checkonly', str(source)])
                render = self.ejecutar_comando(['-charset', 'UTF-8', '-tsvg', str(source)])
                output = source.with_suffix('.svg')
                if render['status'] == 'passed':
                    if not output.is_file():
                        render.update(status='failed', cause='missing_artifact')
                    else:
                        data = output.read_bytes()
                        if b'<svg' not in data or b'Syntax Error' in data or b'Syntax error' in data:
                            render.update(status='failed', cause='invalid_or_error_svg')
                        else:
                            render['artifact_sha256'] = hashlib.sha256(data).hexdigest()
                            carpeta_evidencia = Path(evidence_root) if evidence_root else self.evidence_root
                            if carpeta_evidencia:
                                carpeta_evidencia.mkdir(parents=True, exist_ok=True)
                                nombre_seguro = re.sub(r'[^\w-]+', '_', nombre_proyecto).strip('_') or 'diagrama'
                                fecha_hora = datetime.now(ZoneInfo('America/Lima')).strftime('%Y-%m-%d_%H-%M-%S_%f')
                                target = carpeta_evidencia / f'{nombre_seguro}_{fecha_hora}.svg'
                                with target.open('xb') as archivo:
                                    archivo.write(data)
                                render['artifact'] = str(target.resolve())
                            else:
                                # Evidencia serializable incluso en pruebas sin persistencia.
                                render['artifact_svg'] = data.decode('utf-8')
                result['render'] = render
        except OSError as exc:
            result['render'] = {'status': 'failed', 'cause': 'permissions' if isinstance(exc, PermissionError) else 'environment',
                                'reason': str(exc)}
        return result
