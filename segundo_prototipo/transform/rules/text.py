"""Reglas generales de texto."""
import pandas as pd

from config.canonical_values import TEXTUAL_NULLS


def normalize_text_spaces(series: pd.Series) -> pd.Series:
    return (
        series.astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )


def normalize_text_nulls(series: pd.Series) -> pd.Series:
    mask = (
        series.astype("string")
        .str.strip()
        .str.lower()
        .isin(TEXTUAL_NULLS)
    )
    result = series.copy()
    result.loc[mask] = pd.NA
    return result
