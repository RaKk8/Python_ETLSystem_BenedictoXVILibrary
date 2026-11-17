"""Vista del estado de las etapas ETL. Muestra hechos disponibles, no actividad simulada."""
import streamlit as st


def render_view_process():
    st.markdown('<div class="eyebrow">ETL Workspace / Process</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">View Process</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Resumen de las etapas del pipeline y su estado conocido.</div>', unsafe_allow_html=True)
    record = st.session_state.get("current_run")
    if not record:
        st.info("Aún no hay una ejecución para inspeccionar. Ejecuta el pipeline desde Load File.")
        completed = False
    else:
        completed = bool(record.get("result", {}).get("hojas"))
        st.caption(f"Última ejecución: {record['id']} · {record['file_name']}")
    steps = [
        ("01", "Extract", "Lectura del Excel, detección de hojas y mapeo de columnas", completed),
        ("02", "Transform", "Normalización, conversión de tipos, auditoría y cuarentena", completed),
        ("03", "Load / Export", "Exportación de resultados en Excel, JSON y CSV", completed),
        ("04", "PostgreSQL persistence", "Persistencia en base de datos", False),
    ]
    for number, title, description, done in steps:
        with st.container(border=True):
            c1,c2,c3 = st.columns([.7, 4, 1.3])
            c1.markdown(f"### {number}")
            c2.markdown(f"**{title}**")
            c2.caption(description)
            if title == "PostgreSQL persistence": c3.warning("Pendiente")
            elif done: c3.success("Disponible")
            else: c3.info("Sin ejecutar")
    st.caption("Los estados reflejan la última ejecución conocida. No es todavía un monitor de logs en tiempo real.")
