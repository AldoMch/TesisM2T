"""Acceso compatible al código de Fase 5, ahora agrupado en la carpeta fase5."""
import sys
from fase5 import reporte_validacion

if __name__ == '__main__':
    raise SystemExit(reporte_validacion.ejecutar_fase5())

# Conserva también las importaciones de quienes utilizaban este módulo.
sys.modules[__name__] = reporte_validacion
