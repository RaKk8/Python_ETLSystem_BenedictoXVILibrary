"""Reglas relacionadas con períodos."""
import re
import pandas as pd


def correct_period_year(series: pd.Series, expected_year: int = 2025) -> pd.Series:
    pattern = re.compile(r"([A-Za-zÀ-ÿ]+)\s+(\d{4})")

    def correct(value):
        if pd.isna(value):
            return value

        text = str(value).strip()
        match = pattern.match(text)

        if not match:
            return value

        month_name, year_text = match.groups()

        if int(year_text) != expected_year:
            return f"{month_name} {expected_year}"

        return value

    return series.map(correct)
