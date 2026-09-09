"""
Módulo Transform — Prototipo funcional ETL
Biblioteca Benedicto XVI (UPB)

Implementa las 9 reglas de calidad de datos (R1-R9), documentadas y
validadas con dos consolidados reales (2025 y 2023). Cada regla se aplica
de forma independiente, reporta su efecto al log de auditoría (RF13) y,
cuando corresponde, envía registros no procesables a cuarentena (RF12)
en vez de detener el pipeline.

Numeración de requisitos vigente (Requisitos_ETL.docx): RF07-RF14.
"""

import re
import pandas as pd

SEDE_CANONICA = {
    "MEDELLIN": "Medellín", "MEDELLÍN": "Medellín", "MEDELLín": "Medellín",
    "Medellin": "Medellín", "Medellín": "Medellín",
    "BUCARAMANGA": "Bucaramanga", "Bucaramanga": "Bucaramanga",
    "MONTERIA": "Montería", "Montería": "Montería", "Monteria": "Montería",
    "PALMIRA": "Palmira", "Palmira": "Palmira",
    "BOGOTA": "Bogotá", "Bogotá": "Bogotá",
    "CLINICA": "Clínica", "Clínica": "Clínica",
    "VIRTUAL": "Virtual", "Virtual": "Virtual",
    "ANONIMO": "Anónimo", "Anónimo": "Anónimo",
}

NULOS_TEXTUALES = {"none", "n/a", "na", "null", "-", ""}

MESES_ES = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6,
    "julio": 7, "agosto": 8, "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
}


def _log(auditoria, regla, columna, afectados, detalle=""):
    auditoria.append({"regla": regla, "columna": columna, "registros_afectados": afectados, "detalle": detalle})


def corregir_encoding(df, auditoria):
    """R9 (mojibake UTF-8/Latin-1) — corresponde a RF09."""
    campos_texto = ["recurso", "escuela", "tipo_usuario", "carrera", "perfil_usuario", "sede"]
    total_afectados = 0

    def reparar(valor):
        nonlocal total_afectados
        if pd.isna(valor):
            return valor
        texto = str(valor)
        if not any(marcador in texto for marcador in ("Ã", "Â", "�")):
            return valor
        try:
            reparado = texto.encode("latin-1").decode("utf-8")
            total_afectados += 1
            return reparado
        except (UnicodeDecodeError, UnicodeEncodeError):
            return valor

    for campo in campos_texto:
        if campo in df.columns:
            df[campo] = df[campo].map(reparar)

    _log(auditoria, "R9_encoding", "múltiples campos de texto", total_afectados)
    return df


def limpiar_espacios(df, auditoria):
    """R4 (espacios) — corresponde a RF10."""
    campos_texto = ["recurso", "escuela", "tipo_usuario", "carrera", "perfil_usuario", "sede"]
    total_afectados = 0
    for campo in campos_texto:
        if campo not in df.columns:
            continue
        original = df[campo].astype("string")
        limpio = original.str.strip().str.replace(r"\s+", " ", regex=True)
        afectados = (original != limpio).sum()
        total_afectados += afectados
        df[campo] = limpio
    _log(auditoria, "R4_espacios", "múltiples campos de texto", int(total_afectados))
    return df


def normalizar_nulos_textuales(df, auditoria):
    """R6 (nulos textuales)."""
    campos_texto = ["recurso", "escuela", "tipo_usuario", "carrera", "perfil_usuario", "sede"]
    total_afectados = 0
    for campo in campos_texto:
        if campo not in df.columns:
            continue
        mask = df[campo].astype("string").str.strip().str.lower().isin(NULOS_TEXTUALES)
        total_afectados += int(mask.sum())
        df.loc[mask, campo] = pd.NA
    _log(auditoria, "R6_nulos_textuales", "múltiples campos de texto", total_afectados)
    return df


def normalizar_sede(df, auditoria):
    """R3 (sede) — corresponde a RF07."""
    if "sede" not in df.columns:
        return df
    original = df["sede"].copy()
    df["sede"] = df["sede"].map(lambda v: SEDE_CANONICA.get(str(v).strip(), v) if pd.notna(v) else v)
    afectados = int((original.astype("string") != df["sede"].astype("string")).sum())
    _log(auditoria, "R3_normalizar_sede", "sede", afectados)
    return df


def corregir_anio_periodo(df, auditoria, anio_esperado):
    """R5 (año) — corresponde a RF08."""
    if "periodo_raw" not in df.columns:
        return df

    afectados = 0

    def corregir(valor):
        nonlocal afectados
        if pd.isna(valor):
            return valor
        texto = str(valor).strip()
        match = re.match(r"([A-Za-zÀ-ÿ]+)\s+(\d{4})", texto)
        if not match:
            return valor
        mes_nombre, anio_texto = match.group(1), match.group(2)
        if int(anio_texto) != anio_esperado:
            afectados += 1
            return f"{mes_nombre} {anio_esperado}"
        return valor

    df["periodo_raw"] = df["periodo_raw"].map(corregir)
    _log(auditoria, "R5_corregir_anio", "periodo_raw", afectados, detalle=f"año esperado = {anio_esperado}")
    return df


def convertir_tipos(df, auditoria):
    """Conversión de tipos — corresponde a RF11."""
    campos_numericos = ["sesiones", "usuarios_unicos_sesiones", "busquedas",
                         "usuarios_unicos_busquedas", "descargas", "usuarios_unicos_descargas", "total"]
    for campo in campos_numericos:
        if campo in df.columns:
            df[campo] = pd.to_numeric(df[campo], errors="coerce")

    def parsear_fecha(valor):
        if pd.isna(valor):
            return pd.NaT
        texto = str(valor).strip().lower()
        match = re.match(r"([a-zà-ÿ]+)\s+(\d{4})", texto)
        if not match:
            return pd.NaT
        mes_nombre, anio_texto = match.group(1), match.group(2)
        mes_num = MESES_ES.get(mes_nombre)
        if mes_num is None:
            return pd.NaT
        try:
            return pd.Timestamp(year=int(anio_texto), month=mes_num, day=1)
        except ValueError:
            return pd.NaT

    if "periodo_raw" in df.columns:
        df["mes_uso"] = df["periodo_raw"].map(parsear_fecha)

    return df


def validar_totales(df, auditoria):
    """Validación de consistencia numérica (no corrige, solo detecta)."""
    if not {"sesiones", "busquedas", "descargas", "total"}.issubset(df.columns):
        df["_total_consistente"] = True
        return df
    suma = df[["sesiones", "busquedas", "descargas"]].sum(axis=1, skipna=True)
    df["_total_consistente"] = (suma == df["total"]) | df["total"].isna()
    inconsistentes = int((~df["_total_consistente"]).sum())
    _log(auditoria, "R7_validar_totales", "total/sesiones/busquedas/descargas", inconsistentes)
    return df


def separar_cuarentena(df, auditoria):
    """R8 (cuarentena) — corresponde a RF12."""
    motivo = pd.Series([None] * len(df), index=df.index, dtype="object")
    motivo[df["mes_uso"].isna()] = "Fecha de período no parseable"
    motivo[(~df["_total_consistente"]) & motivo.isna()] = "Inconsistencia: Total ≠ Sesiones+Búsquedas+Descargas"

    df["_motivo_cuarentena"] = motivo
    en_cuarentena = df[motivo.notna()].copy()
    limpios = df[motivo.isna()].copy()

    _log(auditoria, "R8_cuarentena", "mes_uso / total", len(en_cuarentena))
    return limpios, en_cuarentena


def descartar_columnas_vacias(df, auditoria, umbral=0.95):
    """R2 (columnas vacías) — red de seguridad general."""
    if len(df) == 0:
        return df
    columnas_a_descartar = [c for c in df.columns
                             if not c.startswith("_") and df[c].isna().mean() > umbral]
    if columnas_a_descartar:
        df = df.drop(columns=columnas_a_descartar)
    _log(auditoria, "R2_columnas_vacias", str(columnas_a_descartar), len(columnas_a_descartar))
    return df


def transformar(df, anio_esperado):
    """
    Punto de entrada del módulo Transform.
    Aplica todas las reglas en orden y retorna (df_limpio, df_cuarentena, log_auditoria).
    """
    auditoria = []

    df = corregir_encoding(df, auditoria)
    df = limpiar_espacios(df, auditoria)
    df = normalizar_nulos_textuales(df, auditoria)
    df = normalizar_sede(df, auditoria)
    df = corregir_anio_periodo(df, auditoria, anio_esperado)
    df = convertir_tipos(df, auditoria)
    df = validar_totales(df, auditoria)
    df = descartar_columnas_vacias(df, auditoria)

    df_limpio, df_cuarentena = separar_cuarentena(df, auditoria)

    return df_limpio, df_cuarentena, pd.DataFrame(auditoria)
