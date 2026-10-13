"""Conversión de tipos y períodos."""
import re
import pandas as pd

from config.canonical_values import MONTHS_ES


NUMERIC_COLUMNS = [
    "sesiones",
    "usuarios_unicos_sesiones",
    "busquedas",
    "usuarios_unicos_busquedas",
    "descargas",
    "usuarios_unicos_descargas",
    "total",
]


def cast_numeric_columns(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()

    for column in NUMERIC_COLUMNS:
        if column in result.columns:
            result[column] = pd.to_numeric(
                result[column],
                errors="coerce",
            )

    return result


def cast_period_column(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()

    if "periodo_raw" not in result.columns:
        return result

    def parse(value):
        if pd.isna(value):
            return pd.NaT

        match = re.match(
            r"([a-zà-ÿ]+)\s+(\d{4})",
            str(value).strip().lower(),
        )
        if not match:
            return pd.NaT

        month_name, year_text = match.groups()
        month_number = MONTHS_ES.get(month_name)

        if month_number is None:
            return pd.NaT

        try:
            return pd.Timestamp(
                year=int(year_text),
                month=month_number,
                day=1,
            )
        except ValueError:
            return pd.NaT

    result["mes_uso"] = result["periodo_raw"].map(parse)
    return result
