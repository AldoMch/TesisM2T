"""Incluye las pruebas de Fase 5 en el comando general de pruebas del proyecto."""
from pathlib import Path


def load_tests(loader, suite, pattern):
    """Descubre las pruebas agrupadas dentro de la carpeta de Fase 5."""
    raiz = Path(__file__).resolve().parents[1]
    return loader.discover(str(raiz / 'fase5' / 'tests'), pattern=pattern or 'test*.py',
                           top_level_dir=str(raiz))
