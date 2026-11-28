"""Vista de carga y ejecución del pipeline."""
from datetime import datetime
import time
import streamlit as st
from config.settings import SETTINGS
from pipeline.orchestrator import process_file


def render_load_file():
    st.markdown('<div class="eyebrow">ETL Workspace / Load</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Load File / Execute Pipeline</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Carga el consolidado Excel, configura el año esperado y ejecuta el procesamiento.</div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("## **· Seleccionar documento**")

        # Color del botón para seleccionar el archivo
        st.markdown("""
            <style>
                [data-testid="stFileUploader"] [data-testid="stWidgetLabel"] p {
                    color: #202020 !important;
                }

                [data-testid="stFileUploader"] button {
                    background-color: #912A2A;
                    color: white;
                }
            </style>
        """, unsafe_allow_html=True)

        uploaded = st.file_uploader(
            "Selecciona el consolidado de uso (.xlsx)",
            type=["xlsx"],
            key="etl_file_upload",
            help="El archivo se procesa en el servidor de aplicación."
        )

        if uploaded:
            st.success(f"Archivo listo: {uploaded.name} · {uploaded.size / 1024:,.1f} KB")

            expected_year = st.number_input(
                "Año esperado",
                min_value=SETTINGS.min_year,
                max_value=SETTINGS.max_year,
                value=2025,
                step=1
            ) 
        if st.button("▶  EJECUTAR PIPELINE", type="primary", use_container_width=True, disabled=uploaded is None):
            started = datetime.now()
            with st.status("Procesando archivo…", expanded=True) as status:
                try:
                    st.write("Extract · leyendo hojas y normalizando encabezados")
                    result = process_file(uploaded, uploaded.name, int(expected_year))
                    st.write("Transform · aplicando reglas y separando cuarentena")
                    status.update(label="Pipeline finalizado", state="complete", expanded=False)
                except Exception as exc:
                    status.update(label="Error durante la ejecución", state="error", expanded=True)
                    st.exception(exc)
                    return
            finished = datetime.now()
            run_id = f"RUN-{started:%Y%m%d-%H%M%S}"
            record = {"id": run_id, "file_name": uploaded.name, "expected_year": int(expected_year), "started_at": started, "finished_at": finished, "status": "Completada" if result.get("hojas") else "Sin hojas reconocidas", "result": result}
            st.session_state["current_run"] = record
            st.session_state["resultado"] = result
            st.session_state["nombre_archivo"] = uploaded.name
            history = st.session_state.setdefault("execution_history", [])
            history.insert(0, record)
            st.session_state["active_view"] = "Data Results"
            st.success("Ejecución registrada en el historial de esta sesión.")
            st.rerun()
##    st.info("La barra lateral solo permite navegar. La ejecución se inicia exclusivamente desde esta vista.")
