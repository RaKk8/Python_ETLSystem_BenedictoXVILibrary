"""Composición principal del frontend; sin lógica de negocio ETL."""
import streamlit as st
from ui.theme import apply_theme
from ui.components.branding import render_topbar
from ui.views.login import render_login
from ui.views.sidebar import render_sidebar
from ui.views.load_file import render_load_file
from ui.views.data_results import render_data_results
from ui.views.execution_history import render_execution_history
from ui.views.view_process import render_view_process
from ui.views.quarantine import render_quarantine


def render_app():
    st.set_page_config(page_title="ETL Biblioteca UPB", page_icon="📚", layout="wide", initial_sidebar_state="expanded")
    apply_theme()
    st.session_state.setdefault("authenticated", False)
    st.session_state.setdefault("active_view", "Load File / Execute Pipeline")
    st.session_state.setdefault("execution_history", [])
    if not st.session_state["authenticated"]:
        render_login()
        return
    render_sidebar()
    render_topbar()
    view = st.session_state.get("active_view", "Load File / Execute Pipeline")
    if view == "Load File / Execute Pipeline": render_load_file()
    elif view == "Data Results": render_data_results()
    elif view == "Execution History": render_execution_history()
    elif view == "View Process": render_view_process()
    elif view == "Quarantine": render_quarantine()
    else: render_load_file()
