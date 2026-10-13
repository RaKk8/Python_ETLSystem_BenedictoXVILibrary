"""Reglas de normalización de valores categóricos."""
import pandas as pd

from config.canonical_values import SEDE_CANONICA, ESCUELA_CANONICA


def normalize_site(series: pd.Series) -> pd.Series:
    return series.map(
        lambda value: (
            SEDE_CANONICA.get(str(value).strip(), value)
            if pd.notna(value)
            else value
        )
    )


def normalize_school(series: pd.Series) -> pd.Series:
    def normalize(value):
        if pd.isna(value):
            return value

        text = str(value).strip()

        # 1. Excepción conocida.
        if text in ESCUELA_CANONICA:
            return ESCUELA_CANONICA[text]

        # 2. Respaldo definido por RF07.
        return text.title()

    return series.map(normalize)
