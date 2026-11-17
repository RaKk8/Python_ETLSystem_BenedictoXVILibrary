"""Reglas de codificación de texto."""
import pandas as pd


TEXT_COLUMNS = {
    "recurso",
    "escuela",
    "tipo_usuario",
    "carrera",
    "perfil_usuario",
    "sede",
}


def repair_encoding(series: pd.Series) -> pd.Series:
    def repair(value):
        if pd.isna(value):
            return value

        text = str(value)
        if not any(marker in text for marker in ("Ã", "Â")):
            return value

        try:
            return text.encode("latin-1").decode("utf-8")
        except (UnicodeDecodeError, UnicodeEncodeError):
            return value

    return series.map(repair)
