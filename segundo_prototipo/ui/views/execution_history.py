"""Historial en memoria de las ejecuciones de la sesión actual."""
import streamlit as st


def render_execution_history():
    st.markdown('<div class="eyebrow">ETL Workspace / Monitoring</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Execution History</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Seguimiento de las ejecuciones realizadas durante esta sesión.</div>', unsafe_allow_html=True)
    history = st.session_state.get("execution_history", [])
    if not history:
        st.info("No hay ejecuciones registradas en esta sesión.")
        st.caption("La persistencia entre sesiones se incorporará cuando se implemente el almacenamiento.")
        return
    total_clean = sum(sum(len(v["limpio"]) for v in r["result"].get("hojas", {}).values()) for r in history)
    total_quarantine = sum(sum(len(v["cuarentena"]) for v in r["result"].get("hojas", {}).values()) for r in history)
    a,b,c = st.columns(3)
    a.metric("Total de ejecuciones", len(history))
    b.metric("Registros limpios", f"{total_clean:,}")
    c.metric("En cuarentena", f"{total_quarantine:,}")
    st.markdown("### Ejecuciones")
    rows = [{"Run ID": r["id"], "Fecha": r["started_at"].strftime("%Y-%m-%d %H:%M:%S"), "Archivo": r["file_name"], "Año": r["expected_year"], "Estado": r["status"], "Duración (s)": round((r["finished_at"]-r["started_at"]).total_seconds(), 2)} for r in history]
    st.dataframe(rows, use_container_width=True, hide_index=True)
    selected_id = st.selectbox("Consultar contenido de una ejecución", [r["id"] for r in history])
    selected = next(r for r in history if r["id"] == selected_id)
    st.markdown(f"#### Detalle de `{selected['id']}`")
    st.caption(f"Archivo: {selected['file_name']} · Estado: {selected['status']}")
    if selected["result"].get("hojas"):
        sheet_names = list(selected["result"]["hojas"])
        sheet = st.selectbox("Hoja", sheet_names, key=f"history_sheet_{selected_id}")
        data = selected["result"]["hojas"][sheet]
        x,y,z = st.columns(3)
        x.metric("Limpios", len(data["limpio"]))
        y.metric("Cuarentena", len(data["cuarentena"]))
        z.metric("Auditoría", len(data["auditoria"]))
        t1,t2,t3 = st.tabs(["Datos limpios", "Cuarentena", "Auditoría"])
        with t1: st.dataframe(data["limpio"], use_container_width=True, hide_index=True)
        with t2: st.dataframe(data["cuarentena"], use_container_width=True, hide_index=True)
        with t3: st.dataframe(data["auditoria"], use_container_width=True, hide_index=True)
    st.warning("Este historial vive en la memoria de la sesión de Streamlit; no sobrevive a reinicios ni reemplaza un historial persistente en PostgreSQL.")
