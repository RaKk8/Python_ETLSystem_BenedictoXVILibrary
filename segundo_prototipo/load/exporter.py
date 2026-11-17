"""Exportación temporal del segundo prototipo.

La persistencia PostgreSQL se incorporará en la evolución de Load.
Este módulo mantiene la capacidad de entrega del primer prototipo.
"""
import json
from io import BytesIO

import pandas as pd


def _without_metadata(frame):
    return frame.drop(
        columns=[c for c in frame.columns if c.startswith("_")],
        errors="ignore",
    )


def to_excel_bytes(frame):
    buffer = BytesIO()
    _without_metadata(frame).to_excel(buffer, index=False)
    buffer.seek(0)
    return buffer


def to_json_bytes(frame):
    data = _without_metadata(frame).copy()

    for column in data.select_dtypes(
        include=["datetime64[ns]"]
    ).columns:
        data[column] = data[column].dt.strftime("%Y-%m-%d")

    records = json.loads(
        data.to_json(
            orient="records",
            force_ascii=False,
        )
    )

    return BytesIO(
        json.dumps(
            records,
            ensure_ascii=False,
            indent=2,
        ).encode("utf-8")
    )


def to_csv_bytes(frame):
    buffer = BytesIO()
    frame.to_csv(
        buffer,
        index=False,
        encoding="utf-8-sig",
    )
    buffer.seek(0)
    return buffer
