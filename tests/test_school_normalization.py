import pandas as pd

from transform.rules.canonical import normalize_school


def test_school_exception():
    series = pd.Series(["ADMINISTRACIÓN"])
    result = normalize_school(series)

    assert result.iloc[0] == "Administración"


def test_school_title_case_fallback():
    series = pd.Series(["INGENIERÍA DE SISTEMAS"])
    result = normalize_school(series)

    assert result.iloc[0] == "Ingeniería De Sistemas"
