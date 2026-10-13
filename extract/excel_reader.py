"""Lector de archivos Excel.

Responsabilidad: descubrir hojas, detectar encabezados, leer como texto,
mapear nombres de columnas y añadir trazabilidad estructural.
"""
from io import BytesIO
from pathlib import Path
import openpyxl
import pandas as pd

from config.schema_map import (
    SCHEMA_MAP,
    MINIMUM_COLUMNS,
    IGNORED_SHEET_PREFIXES,
)
from shared.constants import (
    SOURCE_FILE_COLUMN,
    SOURCE_SHEET_COLUMN,
    SOURCE_ROW_COLUMN,
)


class ExcelReader:
    """Implementa la lectura estructural del Excel."""

    def read(self, source, file_name=None):
        if file_name is None and isinstance(source, str):
            file_name = Path(source).name

        if file_name is None:
            raise ValueError("file_name es obligatorio para fuentes en memoria.")

        workbook = openpyxl.load_workbook(
            source,
            data_only=True,
            read_only=True,
        )

        result = {}
        for sheet_name in workbook.sheetnames:
            if self._is_transactional_sheet(sheet_name):
                frame = self._read_sheet(workbook, sheet_name, file_name)
                if frame is not None:
                    result[sheet_name] = frame

        return result

    @staticmethod
    def _is_transactional_sheet(sheet_name):
        return not sheet_name.strip().startswith(IGNORED_SHEET_PREFIXES)

    @staticmethod
    def _detect_header(ws):
        best_row = None
        best_score = 0

        for row_number, values in enumerate(
            ws.iter_rows(
                min_row=1,
                max_row=min(10, ws.max_row),
                values_only=True,
            ),
            start=1,
        ):
            texts = {str(value).strip() for value in values if value is not None}
            score = len(texts & SCHEMA_MAP.keys())

            if score > best_score:
                best_score = score
                best_row = row_number

        return best_row if best_score >= 3 else None

    def _read_sheet(self, workbook, sheet_name, file_name):
        ws = workbook[sheet_name]
        header_row = self._detect_header(ws)

        if header_row is None:
            return None

        rows = ws.iter_rows(
            min_row=header_row,
            max_row=ws.max_row,
            values_only=True,
        )
        headers = list(next(rows))
        data = [row for row in rows if any(value is not None for value in row)]

        frame = pd.DataFrame(data, columns=headers)

        canonical_columns = {
            column: SCHEMA_MAP[column]
            for column in frame.columns
            if column in SCHEMA_MAP
        }

        frame = frame[
            list(canonical_columns.keys())
        ].rename(columns=canonical_columns)

        missing = MINIMUM_COLUMNS - set(frame.columns)
        if missing:
            raise ValueError(
                f"La hoja '{sheet_name}' no contiene columnas mínimas: {sorted(missing)}"
            )

        frame[SOURCE_FILE_COLUMN] = file_name
        frame[SOURCE_SHEET_COLUMN] = sheet_name
        frame[SOURCE_ROW_COLUMN] = range(
            header_row + 1,
            header_row + 1 + len(frame),
        )

        return frame
