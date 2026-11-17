"""Consulta de registros en cuarentena de la ejecución actual."""
import streamlit as st
from load.exporter import to_csv_bytes


def render_quarantine():
    st.markdown('<div class="eyebrow">ETL Workspace / Data Quality</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Quarantine</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Registros que requieren revisión por reglas de validación.</div>', unsafe_allow_html=True)
    record = st.session_state.get("current_run")
    if not record:
        st.info("No hay una ejecución disponible. Primero procesa un archivo desde Load File.")
        return
    sheets = record["result"].get("hojas", {})
    if not sheets:
        st.info("La última ejecución no contiene hojas transaccionales reconocidas.")
        return
    sheet = st.selectbox("Hoja", list(sheets), key="quarantine_sheet")
    frame = sheets[sheet]["cuarentena"]
    st.metric("Registros en cuarentena", f"{len(frame):,}")
    if frame.empty:
        st.success("No se encontraron registros en cuarentena en esta hoja.")
    else:
        st.dataframe(frame, use_container_width=True, hide_index=True, height=420)
        st.download_button("Descargar registros en cuarentena (CSV)", to_csv_bytes(frame), f"cuarentena_{sheet.replace(' ', '_')}.csv", "text/csv")
    st.warning("La corrección en pantalla y el reprocesamiento de registros no están implementados en esta entrega.")
