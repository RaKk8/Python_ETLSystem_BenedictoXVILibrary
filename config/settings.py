"""Configuración de la aplicación.

No contiene reglas de negocio. Los valores configurables del sistema se
centralizan aquí para evitar dispersarlos por los módulos.
"""
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class AppSettings:
    min_year: int = 2000
    max_year: int = 2100
    default_year: int = datetime.now().year


SETTINGS = AppSettings()
