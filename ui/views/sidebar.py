"""Vista de configuración de ejecución."""
import streamlit as st


def render_sidebar(default_year):
    with st.sidebar:
        st.header("Configuración de ejecución")

        uploaded_file = st.file_uploader(
            "Consolidado de uso (.xlsx)",
            type=["xlsx"],
        )

        expected_year = st.number_input(
            "Año esperado del consolidado",
            min_value=2000,
            max_value=2100,
            value=default_year,
            step=1,
        )

        execute = st.button(
            "▶ Ejecutar pipeline",
            type="primary",
            use_container_width=True,
            disabled=uploaded_file is None,
        )

        st.divider()
        st.caption(
            "El año esperado se utiliza para las reglas de período."
        )

    return uploaded_file, expected_year, execute
