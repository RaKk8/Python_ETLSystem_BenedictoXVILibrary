"""
Orquestador del pipeline — versión adaptada para la interfaz Streamlit
Biblioteca Benedicto XVI (UPB)

A diferencia de la versión de consola original, `procesar_archivo()` no
imprime resultados: los retorna como un diccionario de datos, para que
app.py decida cómo mostrarlos en pantalla.
"""

import extract
import transform


def procesar_archivo(archivo_bytes, nombre_archivo, anio_esperado):
    """
    Ejecuta Extract -> Transform sobre todas las hojas transaccionales
    del archivo, y valida consistencia si existen hojas semestrales +
    anual (caso del consolidado 2025). Retorna un diccionario:

    {
        "hojas": {nombre_hoja: {"limpio": df, "cuarentena": df, "auditoria": df}},
        "hoja_principal": nombre de la hoja con más filas (para exportar),
        "validacion_cruzada": lista de strings con el resultado de la validación,
    }
    """
    hojas_extraidas = extract.extraer(archivo_bytes, nombre_archivo=nombre_archivo)

    resultados = {}
    for nombre_hoja, df in hojas_extraidas.items():
        df_limpio, df_cuarentena, df_auditoria = transform.transformar(df, anio_esperado)
        resultados[nombre_hoja] = {
            "limpio": df_limpio,
            "cuarentena": df_cuarentena,
            "auditoria": df_auditoria,
        }

    if not resultados:
        return {"hojas": {}, "hoja_principal": None, "validacion_cruzada": [
            "No se encontró ninguna hoja transaccional reconocible en el archivo."
        ]}

    # La hoja "principal" a exportar es la de mayor volumen (heurística simple:
    # si existe una hoja anual consolidada, siempre tendrá más filas que las
    # semestrales por separado).
    hoja_principal = max(resultados, key=lambda k: len(resultados[k]["limpio"]) + len(resultados[k]["cuarentena"]))

    validacion = _validar_consistencia_hojas(resultados)

    return {
        "hojas": resultados,
        "hoja_principal": hoja_principal,
        "validacion_cruzada": validacion,
    }


def _validar_consistencia_hojas(resultados):
    """
    Si existen hojas que parecen semestrales ('Enero - Junio', 'Julio -
    Diciembre') junto con una hoja anual, compara sus totales. Retorna una
    lista de strings descriptivos del resultado, para mostrarse en pantalla.
    """
    semestrales = [h for h in resultados if h.strip() in ("Enero - Junio", "Julio - Diciembre")]
    anuales = [h for h in resultados if "Ene-Dic" in h.replace(" ", "") or "Consolidado" in h]

    if len(semestrales) < 2 or not anuales:
        return []  # no aplica para este archivo (ej. el consolidado 2023 de una sola hoja)

    anual = anuales[0]
    mensajes = []

    filas_semestrales = sum(len(resultados[h]["limpio"]) + len(resultados[h]["cuarentena"]) for h in semestrales)
    filas_anual = len(resultados[anual]["limpio"]) + len(resultados[anual]["cuarentena"])
    mensajes.append(f"Filas semestrales combinadas: {filas_semestrales} | Filas hoja anual: {filas_anual}")

    if filas_semestrales == filas_anual:
        mensajes.append("✅ Los totales coinciden exactamente.")
    else:
        diferencia = filas_semestrales - filas_anual
        mensajes.append(f"⚠️ Diferencia de {diferencia} filas — requiere revisión manual.")

    for metrica in ["sesiones", "busquedas", "descargas"]:
        suma_sem = sum(resultados[h]["limpio"][metrica].sum() for h in semestrales if metrica in resultados[h]["limpio"])
        suma_anual = resultados[anual]["limpio"][metrica].sum() if metrica in resultados[anual]["limpio"] else 0
        estado = "✅" if suma_sem == suma_anual else "⚠️"
        mensajes.append(f"{estado} Suma de '{metrica}' — semestrales: {suma_sem:,.0f} | anual: {suma_anual:,.0f}")

    return mensajes
