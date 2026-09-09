"""
Prototipo Funcional — Pipeline ETL Biblioteca Benedicto XVI (UPB)
Interfaz mínima en Streamlit (RF38, RF39)

Ejecutar con: streamlit run app.py
"""

import streamlit as st
import pandas as pd
from datetime import datetime

import pipeline
import load

st.set_page_config(page_title="ETL Biblioteca Benedicto XVI", page_icon="📖", layout="wide")

st.title("📖 Prototipo Funcional — Pipeline ETL")
st.caption("Biblioteca Benedicto XVI · UPB — Extract → Transform → Exportación (Excel / JSON)")

# --------------------------------------------------------------------------- Carga y configuración (RF38)
with st.sidebar:
    st.header("Configuración de ejecución")
    archivo_subido = st.file_uploader("Consolidado de uso (.xlsx)", type=["xlsx"])
    anio_esperado = st.number_input("Año esperado del consolidado", min_value=2000, max_value=2100, value=datetime.now().year, step=1)
    ejecutar = st.button("▶ Ejecutar pipeline", type="primary", use_container_width=True, disabled=archivo_subido is None)
    st.divider()
    st.caption("El año esperado se usa para la regla de corrección de período (RF08) — corrige el año del campo de fecha cuando no coincide con el declarado aquí.")

# --------------------------------------------------------------------------- Ejecución
if ejecutar and archivo_subido is not None:
    with st.spinner("Ejecutando Extract → Transform sobre el archivo…"):
        try:
            resultado = pipeline.procesar_archivo(archivo_subido, archivo_subido.name, int(anio_esperado))
        except Exception as e:
            st.error(f"Error al procesar el archivo: {e}")
            st.stop()

    if not resultado["hojas"]:
        st.error("No se encontró ninguna hoja transaccional reconocible en el archivo. "
                 "Verifica que tenga columnas compatibles con el esquema canónico (SCHEMA_MAP).")
        st.stop()

    st.session_state["resultado"] = resultado
    st.session_state["nombre_archivo"] = archivo_subido.name

# --------------------------------------------------------------------------- Resultados (RF39)
if "resultado" in st.session_state:
    resultado = st.session_state["resultado"]
    hoja_principal = resultado["hoja_principal"]
    datos_principal = resultado["hojas"][hoja_principal]

    st.success(f"Ejecución completada sobre **{st.session_state['nombre_archivo']}**")

    # --- Selector de hoja, si el archivo tiene varias -----------------------
    nombres_hojas = list(resultado["hojas"].keys())
    if len(nombres_hojas) > 1:
        hoja_elegida = st.selectbox(
            "El archivo tiene varias hojas — elige cuál exportar:",
            nombres_hojas,
            index=nombres_hojas.index(hoja_principal),
        )
    else:
        hoja_elegida = nombres_hojas[0]

    datos = resultado["hojas"][hoja_elegida]

    # --- Métricas de resumen -------------------------------------------------
    col1, col2, col3 = st.columns(3)
    col1.metric("Registros limpios", f"{len(datos['limpio']):,}")
    col2.metric("En cuarentena", f"{len(datos['cuarentena']):,}")
    col3.metric("Reglas aplicadas", f"{len(datos['auditoria']):,}")

    # --- Validación cruzada (si aplica) --------------------------------------
    if resultado["validacion_cruzada"]:
        with st.expander("🔍 Validación cruzada entre hojas (semestrales vs. anual)", expanded=True):
            for linea in resultado["validacion_cruzada"]:
                st.write(linea)

    # --- Auditoría de transformaciones ---------------------------------------
    st.subheader("Auditoría de transformaciones aplicadas")
    st.dataframe(
        datos["auditoria"][["regla", "columna", "registros_afectados", "detalle"]],
        use_container_width=True, hide_index=True,
    )

    # --- Cuarentena -----------------------------------------------------------
    if len(datos["cuarentena"]) > 0:
        with st.expander(f"⚠️ Registros en cuarentena ({len(datos['cuarentena'])})"):
            st.dataframe(datos["cuarentena"], use_container_width=True, hide_index=True)

    # --- Vista previa de datos limpios -----------------------------------------
    st.subheader(f"Vista previa — {hoja_elegida}")
    st.dataframe(datos["limpio"].head(50), use_container_width=True, hide_index=True)

    # --- Descargas (RF39) -------------------------------------------------------
    st.subheader("Descargar resultados")
    d1, d2, d3, d4 = st.columns(4)

    d1.download_button(
        "⬇ Excel (datos limpios)",
        data=load.generar_excel_bytes(datos["limpio"]),
        file_name=f"datos_limpios_{hoja_elegida.replace(' ', '_')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )
    d2.download_button(
        "⬇ JSON (datos limpios)",
        data=load.generar_json_bytes(datos["limpio"]),
        file_name=f"datos_limpios_{hoja_elegida.replace(' ', '_')}.json",
        mime="application/json",
        use_container_width=True,
    )
    d3.download_button(
        "⬇ CSV (cuarentena)",
        data=load.generar_csv_bytes(datos["cuarentena"]),
        file_name=f"cuarentena_{hoja_elegida.replace(' ', '_')}.csv",
        mime="text/csv",
        use_container_width=True,
        disabled=len(datos["cuarentena"]) == 0,
    )
    d4.download_button(
        "⬇ CSV (log de auditoría)",
        data=load.generar_csv_bytes(datos["auditoria"]),
        file_name=f"log_auditoria_{hoja_elegida.replace(' ', '_')}.csv",
        mime="text/csv",
        use_container_width=True,
    )
else:
    st.info("Sube un archivo Excel en el panel izquierdo y presiona **Ejecutar pipeline** para comenzar.")
