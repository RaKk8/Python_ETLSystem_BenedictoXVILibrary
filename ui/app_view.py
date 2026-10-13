"""Composición de la interfaz Streamlit.

No contiene reglas ETL. Su responsabilidad es ensamblar las vistas.
"""
import streamlit as st
from datetime import datetime

from pipeline.orchestrator import process_file
from load.exporter import to_excel_bytes, to_json_bytes, to_csv_bytes
from ui.views.sidebar import render_sidebar
from ui.views.results import render_results


def render_app():
    st.set_page_config(
        page_title="ETL Biblioteca Benedicto XVI",
        page_icon="📖",
        layout="wide",
    )

    st.title("📖 Segundo prototipo — Pipeline ETL")
    st.caption(
        "Biblioteca Benedicto XVI · UPB — "
        "Extract → Transform → Exportación"
    )

    uploaded_file, expected_year, execute = render_sidebar(
        default_year=datetime.now().year
    )

    if execute and uploaded_file is not None:
        with st.spinner("Ejecutando Extract → Transform..."):
            try:
                result = process_file(
                    uploaded_file,
                    uploaded_file.name,
                    int(expected_year),
                )
            except Exception as exc:
                st.error(f"Error al procesar el archivo: {exc}")
                st.stop()

        st.session_state["resultado"] = result
        st.session_state["nombre_archivo"] = uploaded_file.name

    if "resultado" in st.session_state:
        render_results(
            st.session_state["resultado"],
            st.session_state["nombre_archivo"],
            to_excel_bytes,
            to_json_bytes,
            to_csv_bytes,
        )
    else:
        st.info(
            "Sube un archivo Excel y presiona "
            "**Ejecutar pipeline** para comenzar."
        )
