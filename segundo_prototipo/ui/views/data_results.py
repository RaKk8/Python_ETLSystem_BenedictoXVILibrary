"""Resultados de la ejecución actual y exportaciones."""
import streamlit as st
from load.exporter import to_excel_bytes, to_json_bytes, to_csv_bytes


def _metric(label, value, hint=""):
    st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value:,}</div><div class="small-muted">{hint}</div></div>', unsafe_allow_html=True)


def render_data_results(record=None):
    st.markdown('<div class="eyebrow">ETL Workspace / Results</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Data Results</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Consulta datos procesados, auditoría y registros en cuarentena.</div>', unsafe_allow_html=True)
    record = record or st.session_state.get("current_run")
    if not record:
        st.info("Todavía no hay resultados. Ve a **Cargar archivo** para ejecutar el pipeline.")
        return
    result = record["result"]
    if not result.get("hojas"):
        st.warning("La ejecución no produjo hojas transaccionales reconocidas.")
        return
    st.caption(f"Archivo: **{record['file_name']}** · Run ID: `{record['id']}` · Año esperado: {record['expected_year']}")
    sheets = list(result["hojas"].keys())
    default = result.get("hoja_principal") or sheets[0]
    sheet = st.selectbox("Hoja del consolidado", sheets, index=sheets.index(default) if default in sheets else 0)
    data = result["hojas"][sheet]
    clean, quarantine, audit = data["limpio"], data["cuarentena"], data["auditoria"]
    cols = st.columns(3)
    with cols[0]: _metric("Registros limpios", len(clean), "Disponibles para exportación")
    with cols[1]: _metric("En cuarentena", len(quarantine), "Requieren revisión")
    with cols[2]: _metric("Eventos de auditoría", len(audit), "Reglas registradas")
    st.markdown("### Datos limpios")
    st.dataframe(clean, use_container_width=True, hide_index=True, height=340)
    st.markdown("### Exportaciones")
    c1, c2, c3 = st.columns(3)
    safe_sheet = sheet.replace(" ", "_").replace("/", "-")
    c1.download_button("Descargar Excel", to_excel_bytes(clean), f"datos_limpios_{safe_sheet}.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    c2.download_button("Descargar JSON", to_json_bytes(clean), f"datos_limpios_{safe_sheet}.json", "application/json", use_container_width=True)
    c3.download_button("Descargar CSV de cuarentena", to_csv_bytes(quarantine), f"cuarentena_{safe_sheet}.csv", "text/csv", use_container_width=True, disabled=quarantine.empty)
    with st.expander("Ver auditoría", expanded=False):
        st.dataframe(audit, use_container_width=True, hide_index=True)
    with st.expander(f"Ver cuarentena ({len(quarantine):,})", expanded=False):
        if quarantine.empty: st.success("No hay registros en cuarentena para esta hoja.")
        else: st.dataframe(quarantine, use_container_width=True, hide_index=True)
