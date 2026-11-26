"""Componentes de marca institucional."""
from pathlib import Path
import base64
import streamlit as st

ASSETS = Path(__file__).resolve().parents[2] / "assets"
LOGO = ASSETS / "upb_logotipo_blanco.png"
SHIELD = ASSETS / "upb_escudo_blanco.png"


def render_topbar():
    if LOGO.exists():
        encoded = base64.b64encode(LOGO.read_bytes()).decode("ascii")
        st.markdown(
            f'<div class="upb-topbar"><img alt="Universidad Pontificia Bolivariana" '
            f'src="data:image/png;base64,{encoded}" /></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown('<div class="upb-topbar"><strong>Universidad Pontificia Bolivariana</strong></div>', unsafe_allow_html=True)



def render_shield(width=78):
    if SHIELD.exists():
        encoded = base64.b64encode(SHIELD.read_bytes()).decode("ascii")

        st.markdown(
            f"""
            <div style="
                width:100%;
                display:flex;
                justify-content:center;
                align-items:center;
                text-align:center;
            ">
                <img
                    src="data:image/png;base64,{encoded}"
                    width="{width}"
                    style="display:block; margin:0 auto;"
                />
            </div>
            """,
            unsafe_allow_html=True,
        )
