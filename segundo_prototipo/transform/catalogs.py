"""Catálogo de reglas.

El orden de esta lista define el orden de ejecución.
Para desactivar una regla se cambia enabled=True/False.
Para agregar una regla se incorpora aquí sin modificar el orquestador.
"""
from .models import TransformationRule
from .rules.encoding import repair_encoding
from .rules.text import normalize_text_spaces, normalize_text_nulls
from .rules.canonical import normalize_school, normalize_site
from .rules.period import correct_period_year
from .rules.types import cast_numeric_columns, cast_period_column


RULES = [
    TransformationRule(
        "R03",
        "Normalización de encoding",
        "*",
        repair_encoding,
        "Corrige mojibake UTF-8/Latin-1 en campos de texto.",
    ),
    TransformationRule(
        "R04",
        "Normalización de espacios",
        "*",
        normalize_text_spaces,
        "Elimina espacios exteriores y normaliza espacios internos.",
    ),
    TransformationRule(
        "R06",
        "Normalización de nulos textuales",
        "*",
        normalize_text_nulls,
        "Convierte representaciones textuales de nulo a NA.",
    ),
    TransformationRule(
        "R07-SEDE",
        "Normalización de sede",
        "sede",
        normalize_site,
        "Aplica catálogo canónico de sedes.",
    ),
    TransformationRule(
        "R07-ESCUELA",
        "Normalización de escuela",
        "escuela",
        normalize_school,
        "Aplica excepciones canónicas y title case como respaldo.",
    ),
    TransformationRule(
        "R08",
        "Corrección de año del período",
        "periodo_raw",
        correct_period_year,
        "Corrige el año declarado del período según el año esperado.",
    ),
]
