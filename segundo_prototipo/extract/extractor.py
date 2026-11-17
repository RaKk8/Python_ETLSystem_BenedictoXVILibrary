"""Orquestación de extracción.

RF01-RF06 según la versión final de Requisitos ETL.docx.
No limpia valores ni aplica reglas de negocio.
"""
from .excel_reader import ExcelReader


def extract_file(source, file_name=None):
    """Extrae las hojas reconocibles y devuelve DataFrames canónicos."""
    reader = ExcelReader()
    return reader.read(source, file_name=file_name)
