"""
Módulo Load (exportación) — Prototipo funcional ETL
Biblioteca Benedicto XVI (UPB)

En esta iteración, "cargar" significa entregar los datos limpios en Excel
y JSON (RF36, RF37) — la carga real a PostgreSQL queda para la siguiente
iteración (HU-10 del backlog, diferida).

Cada función tiene una versión que escribe a disco (uso desde consola/
pipeline.py) y una versión que genera el archivo en memoria (BytesIO),
que es la que usa app.py para ofrecer los archivos como descarga directa
sin dejar archivos temporales en el servidor.
"""

import json
from io import BytesIO
import pandas as pd


def _quitar_metadatos(df):
    return df.drop(columns=[c for c in df.columns if c.startswith("_")], errors="ignore")


# --------------------------------------------------------------------------- Excel
def generar_excel_bytes(df):
    """Genera el archivo Excel de datos limpios en memoria. (RF36)"""
    df_export = _quitar_metadatos(df)
    buffer = BytesIO()
    df_export.to_excel(buffer, index=False)
    buffer.seek(0)
    return buffer


def cargar_a_excel(df, ruta_salida):
    """Versión de disco (uso desde pipeline.py / consola)."""
    buffer = generar_excel_bytes(df)
    with open(ruta_salida, "wb") as f:
        f.write(buffer.getbuffer())
    print(f"  [OK] Datos limpios exportados a Excel: {ruta_salida} ({len(df)} filas)")


# --------------------------------------------------------------------------- JSON
def generar_json_bytes(df):
    """Genera el archivo JSON de datos limpios en memoria. (RF37)"""
    df_export = _quitar_metadatos(df).copy()
    for col in df_export.select_dtypes(include=["datetime64[ns]"]).columns:
        df_export[col] = df_export[col].dt.strftime("%Y-%m-%d")
    registros = json.loads(df_export.to_json(orient="records", force_ascii=False))
    texto = json.dumps(registros, ensure_ascii=False, indent=2)
    return BytesIO(texto.encode("utf-8"))


def cargar_a_json(df, ruta_salida):
    """Versión de disco (uso desde pipeline.py / consola)."""
    buffer = generar_json_bytes(df)
    with open(ruta_salida, "wb") as f:
        f.write(buffer.getbuffer())
    print(f"  [OK] Datos limpios exportados a JSON: {ruta_salida}")


# --------------------------------------------------------------------------- Cuarentena / auditoría
def generar_csv_bytes(df):
    buffer = BytesIO()
    df.to_csv(buffer, index=False, encoding="utf-8-sig")
    buffer.seek(0)
    return buffer


def cargar_cuarentena_csv(df_cuarentena, ruta_salida):
    buffer = generar_csv_bytes(df_cuarentena)
    with open(ruta_salida, "wb") as f:
        f.write(buffer.getbuffer())
    print(f"  [OK] Cuarentena exportada a CSV: {ruta_salida} ({len(df_cuarentena)} filas)")


def cargar_auditoria_csv(df_auditoria, ruta_salida):
    buffer = generar_csv_bytes(df_auditoria)
    with open(ruta_salida, "wb") as f:
        f.write(buffer.getbuffer())
    print(f"  [OK] Log de auditoría exportado a CSV: {ruta_salida} ({len(df_auditoria)} reglas registradas)")
