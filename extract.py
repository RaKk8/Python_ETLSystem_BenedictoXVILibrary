"""
Módulo Extract — Prototipo funcional ETL
Biblioteca Benedicto XVI (UPB)

Responsable de: (RF01, RF02, RF03, RF05, RF06)
- Detectar la hoja transaccional dentro del archivo Excel.
- Detectar automáticamente la fila de encabezado (no asume fila fija).
- Mapear columnas heterogéneas del archivo fuente a un esquema canónico interno.
- Etiquetar cada registro con su archivo y hoja de origen (trazabilidad).
- Validar la presencia de columnas canónicas mínimas.

NOTA (adaptación para Streamlit): `extraer()` acepta tanto una ruta de
archivo en disco (str) como un objeto tipo archivo en memoria (BytesIO),
ya que openpyxl soporta ambos de forma nativa. Cuando se usa un objeto en
memoria, el nombre de archivo para trazabilidad se recibe aparte
(`nombre_archivo`), porque un BytesIO no tiene una ruta de la que derivarlo.
"""

import openpyxl
import pandas as pd

# --- Esquema canónico interno --------------------------------------------
SCHEMA_MAP = {
    "Recurso electrónico": "recurso",
    "Recurso": "recurso",                        # variante 2023
    "Año": "anio",
    "Escuela": "escuela",
    "Tipo de usuario": "tipo_usuario",
    "Tipo de Usuario": "tipo_usuario",            # variante 2023
    "Carrera": "carrera",
    "Perfil de usuario": "perfil_usuario",
    "Perfil de Usuario": "perfil_usuario",        # variante 2023
    "Sede": "sede",
    "Sesiones": "sesiones",
    "Usuarios únicos sesiones": "usuarios_unicos_sesiones",
    "U. únicos por sesión": "usuarios_unicos_sesiones",       # variante 2023
    "Búsquedas": "busquedas",
    "Usuarios únicos búsquedas": "usuarios_unicos_busquedas",
    "U. únicos por búsqueda": "usuarios_unicos_busquedas",    # variante 2023
    "Descargas": "descargas",
    "Usuarios únicos descargas": "usuarios_unicos_descargas",
    "U. únicos por descarga": "usuarios_unicos_descargas",    # variante 2023
    "Total": "total",                             # ausente en el archivo 2023
    "MES": "periodo_raw",                         # variante 2025
    "Mes de uso": "periodo_raw",                  # variante 2023
}

COLUMNAS_MINIMAS = {"recurso", "sede", "periodo_raw", "sesiones", "busquedas", "descargas"}
HOJAS_A_IGNORAR_PREFIJO = ("Cifras",)


def detectar_hoja_encabezado(ws):
    """Busca la fila de encabezado dentro de las primeras 10 filas. (RF02)"""
    mejor_fila, mejor_score = None, 0
    for r, valores in enumerate(ws.iter_rows(min_row=1, max_row=min(10, ws.max_row), values_only=True), start=1):
        textos = {str(v).strip() for v in valores if v is not None}
        score = len(textos & SCHEMA_MAP.keys())
        if score > mejor_score:
            mejor_score, mejor_fila = score, r
    return mejor_fila if mejor_score >= 3 else None


def es_hoja_transaccional(nombre_hoja):
    """Descarta hojas de resumen/pivote por convención de nombre. (RF01)"""
    return not nombre_hoja.strip().startswith(HOJAS_A_IGNORAR_PREFIJO)


def extraer_hoja(nombre_archivo, nombre_hoja, wb):
    ws = wb[nombre_hoja]
    fila_encabezado = detectar_hoja_encabezado(ws)

    if fila_encabezado is None:
        print(f"  [OMITIDA] '{nombre_hoja}': no se detectó un encabezado reconocible.")
        return None

    filas_iter = ws.iter_rows(min_row=fila_encabezado, max_row=ws.max_row, values_only=True)
    headers_originales = list(next(filas_iter))
    filas = [fila for fila in filas_iter if any(v is not None for v in fila)]

    df = pd.DataFrame(filas, columns=headers_originales)

    columnas_canonicas = {c: SCHEMA_MAP[c] for c in df.columns if c in SCHEMA_MAP}
    df = df[list(columnas_canonicas.keys())].rename(columns=columnas_canonicas)

    faltantes = COLUMNAS_MINIMAS - set(df.columns)
    if faltantes:
        print(f"  [ERROR] '{nombre_hoja}': faltan columnas canónicas mínimas: {faltantes}")
        return None

    df["_archivo_origen"] = nombre_archivo
    df["_hoja_origen"] = nombre_hoja
    df["_fila_origen"] = range(fila_encabezado + 1, fila_encabezado + 1 + len(df))

    print(f"  [OK] '{nombre_hoja}': encabezado en fila {fila_encabezado}, {len(df)} filas extraídas.")
    return df


def extraer(origen, nombre_archivo=None):
    """
    Punto de entrada del módulo Extract.

    `origen` puede ser:
      - una ruta de archivo en disco (str), o
      - un objeto tipo archivo en memoria (BytesIO), como el que entrega
        Streamlit al subir un archivo.

    `nombre_archivo` es obligatorio si `origen` es un BytesIO (para trazabilidad);
    si `origen` es una ruta, se deriva automáticamente cuando no se especifica.
    """
    if nombre_archivo is None:
        if isinstance(origen, str):
            nombre_archivo = origen.split("/")[-1]
        else:
            raise ValueError("nombre_archivo es obligatorio cuando 'origen' no es una ruta de texto.")

    wb = openpyxl.load_workbook(origen, data_only=True, read_only=True)
    resultados = {}

    print(f"Extract — hojas encontradas en el archivo: {wb.sheetnames}")
    for nombre_hoja in wb.sheetnames:
        if not es_hoja_transaccional(nombre_hoja):
            print(f"  [IGNORADA] '{nombre_hoja}': hoja de resumen/pivote (no transaccional).")
            continue
        df = extraer_hoja(nombre_archivo, nombre_hoja, wb)
        if df is not None:
            resultados[nombre_hoja] = df

    return resultados
