"""Orquestador de transformación.

El orquestador conoce el contrato de las reglas, pero no contiene la lógica
específica de cada regla.
"""
import pandas as pd

from .catalogs import RULES
from .rules.types import cast_numeric_columns, cast_period_column


def transform_frame(frame, expected_year, rules=None):
    data = frame.copy()
    audit = []

    for rule in rules or RULES:
        if not rule.enabled:
            continue

        before = _snapshot(data, rule.column)

        if rule.column == "*":
            data = _apply_global_rule(data, rule.apply)
        elif rule.column in data.columns:
            data[rule.column] = rule.apply(data[rule.column])

        affected = _count_changes(before, data, rule.column)

        audit.append({
            "regla": rule.rule_id,
            "nombre": rule.name,
            "columna": rule.column,
            "registros_afectados": affected,
            "detalle": rule.description,
        })

    # R08 necesita el parámetro de ejecución, por lo que el catálogo anterior
    # sirve como definición, mientras el parámetro se inyecta aquí.
    if "periodo_raw" in data.columns:
        before = data["periodo_raw"].copy()
        from .rules.period import correct_period_year
        data["periodo_raw"] = correct_period_year(
            data["periodo_raw"],
            expected_year,
        )
        affected = int((before.astype("string") != data["periodo_raw"].astype("string")).sum())
        audit.append({
            "regla": "R08",
            "nombre": "Corrección de año del período",
            "columna": "periodo_raw",
            "registros_afectados": affected,
            "detalle": f"año esperado = {expected_year}",
        })

    data = cast_numeric_columns(data)
    data = cast_period_column(data)

    if {"sesiones", "busquedas", "descargas", "total"}.issubset(data.columns):
        total = data[["sesiones", "busquedas", "descargas"]].sum(axis=1, skipna=True)
        data["_total_consistente"] = (
            (total == data["total"]) | data["total"].isna()
        )
    else:
        data["_total_consistente"] = True

    data, quarantine = _split_quarantine(data)

    audit.append({
        "regla": "R12",
        "nombre": "Cuarentena",
        "columna": "mes_uso / total",
        "registros_afectados": len(quarantine),
        "detalle": "Registros con período no parseable o total inconsistente.",
    })

    return data, quarantine, pd.DataFrame(audit)


def _apply_global_rule(frame, function):
    result = frame.copy()
    text_columns = [
        "recurso",
        "escuela",
        "tipo_usuario",
        "carrera",
        "perfil_usuario",
        "sede",
    ]

    for column in text_columns:
        if column in result.columns:
            result[column] = function(result[column])

    return result


def _snapshot(frame, column):
    if column == "*":
        columns = [
            c for c in [
                "recurso", "escuela", "tipo_usuario",
                "carrera", "perfil_usuario", "sede"
            ] if c in frame.columns]
        return frame[columns].copy()

    return frame[column].copy() if column in frame.columns else None


def _count_changes(before, after, column):
    if before is None:
        return 0

    if column == "*":
        return int((before != after[before.columns]).any(axis=1).sum())

    return int(
        (before.astype("string") != after[column].astype("string")).sum()
    )


def _split_quarantine(frame):
    reason = pd.Series(
        [None] * len(frame),
        index=frame.index,
        dtype="object",
    )

    reason[frame["mes_uso"].isna()] = "Fecha de período no parseable"
    reason[
        (~frame["_total_consistente"]) & reason.isna()
    ] = "Inconsistencia: Total ≠ Sesiones+Búsquedas+Descargas"

    result = frame.copy()
    result["_motivo_cuarentena"] = reason

    quarantine = result[reason.notna()].copy()
    clean = result[reason.isna()].copy()

    return clean, quarantine
