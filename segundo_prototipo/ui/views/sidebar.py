"""Navegación global: cambiar de vista no ejecuta el pipeline."""
import streamlit as st
from ui.components.branding import render_shield

VIEWS = [
    ("Load File / Execute Pipeline", "⇧", "Cargar archivo"),
    ("View Process", "◷", "Ver proceso"),
    ("Data Results", "▤", "Visualizar datos"),
    ("Execution History", "◴", "Historial"),
    ("Quarantine", "⚠", "Cuarentena"),
]


def render_sidebar():
    with st.sidebar:
        """ render_shield(58)   """  """ ////////////////////   LOGO  /////////////////""" # References segundo_prototipo\ui\components\branding.py
        st.markdown("### ETL Biblioteca UPB")
        """ st.caption("Workspace · Segundo prototipo") """
        st.divider()
        active = st.session_state.get("active_view", VIEWS[0][0])       ### almacena variables que permanecen disponibles durante la sesion del usuario 
        for view_id, icon, label in VIEWS:
            if st.button(f"{icon}   {label}", key=f"nav_{view_id}", use_container_width=True, type="primary" if active == view_id else "secondary"):
                st.session_state["active_view"] = view_id
                st.rerun()
        st.divider()
        user = st.session_state.get("current_user", {"username": "admin", "role": "Administrador"})
        st.markdown(f"**{user['username']}**")
        """ st.caption(user["role"] + " · Demo") """
        if st.button("⇥  Cerrar sesión", use_container_width=True):
            st.session_state["authenticated"] = False
            st.session_state.pop("current_user", None)
            st.session_state["active_view"] = "Load File / Execute Pipeline"
            st.rerun()
