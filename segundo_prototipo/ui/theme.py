
"""Estilos compartidos del frontend."""
import streamlit as st

BURGUNDY = "#912A2A"
DEEP_RED = "#C00000FF"
UPB_RED = "#FF0000"
GOLD = "#88721B"
BLACK = "#1D1D1B"
LIGHT_GREY = "#F2F2F2"


def apply_theme():
    st.markdown(
        f"""<style>

        /* =====================================================
           CONFIGURACIÓN GENERAL
           ===================================================== */

        :root {{
            --upb-burgundy: {BURGUNDY};
            --upb-red: {DEEP_RED};
            --upb-gold: {GOLD};
        }}

        .stApp {{
            background: #f7f7f7;
            color: #202020;
        }}

        /* =====================================================
           BARRA LATERAL
           ===================================================== */

        [data-testid="stSidebar"] {{
            background: {BURGUNDY};
        }}

        [data-testid="stSidebar"] * {{
            color: #ffffff;
        }}

        [data-testid="stSidebar"] button {{
            border: 1px solid rgba(255,255,255,.35);
            border-radius: 8px;
        }}

        [data-testid="stSidebar"] button:hover {{
            background: {DEEP_RED};
            border-color: white;
        }}

        /* =====================================================
           IDENTIDAD VISUAL Y ENCABEZADOS
           ===================================================== */

        .upb-topbar {{
            background: {BLACK};
            padding: 14px 22px;
            border-radius: 8px 8px 0 0;
            margin-bottom: 22px;
        }}

        .upb-topbar img {{
            max-height: 54px;
            width: auto;
        }}

        .eyebrow {{
            color: {BURGUNDY};
            text-transform: uppercase;
            letter-spacing: .08em;
            font-size: .75rem;
            font-weight: 700;
        }}

        .page-title {{
            font-size: 2rem;
            font-weight: 750;
            margin: 0 0 .25rem 0;
            color: #242424;
        }}

        .page-subtitle {{
            color: #686868;
            margin-bottom: 1.2rem;
        }}

        /* =====================================================
           TARJETAS DE MÉTRICAS PERSONALIZADAS
           ===================================================== */

        .metric-card {{
            background: #fff;
            border: 1px solid #e6e6e6;
            border-radius: 12px;
            padding: 16px;
            min-height: 112px;
        }}

        .metric-label {{
            color: #686868;
            font-size: .85rem;
        }}

        .metric-value {{
            font-size: 1.8rem;
            font-weight: 750;
            margin-top: 6px;
        }}

        /* =====================================================
           MÉTRICAS NATIVAS DE STREAMLIT
           st.metric()
           ===================================================== */

        [data-testid="stMetric"] {{
            background-color: #FFFFFF !important;
            border: 1px solid #E0E0E0 !important;
            border-radius: 10px !important;
            padding: 16px !important;
        }}

        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"],
        [data-testid="stMetricDelta"] {{
            color: #1D1D1B !important;
        }}

        [data-testid="stMetricLabel"] *,
        [data-testid="stMetricValue"] *,
        [data-testid="stMetricDelta"] * {{
            color: #1D1D1B !important;
        }}

        /* =====================================================
           INDICADORES DE ESTADO
           ===================================================== */

        .status-pill {{
            display: inline-block;
            border-radius: 20px;
            padding: 4px 10px;
            font-size: .78rem;
            font-weight: 650;
            background: #e8f5ec;
            color: #176b37;
        }}

        .pending-pill {{
            background: #fff3d4;
            color: #805b00;
        }}

        /* =====================================================
           BOTONES PRINCIPALES
           ===================================================== */

        div.stButton > button[kind="primary"] {{
            background: {BURGUNDY};
            border-color: {BURGUNDY};
            color: #FFFFFF !important;
        }}

        div.stButton > button[kind="primary"]:hover {{
            background: {DEEP_RED};
            border-color: {DEEP_RED};
            color: #FFFFFF !important;
        }}

        /* =====================================================
           BOTONES DE DESCARGA
           ===================================================== */

        div.stDownloadButton > button {{
            background-color: {BLACK} !important;
            color: #FFFFFF !important;
            border-color: {BLACK} !important;
        }}

        div.stDownloadButton > button:hover,
        div.stDownloadButton > button:focus,
        div.stDownloadButton > button:active {{
            background-color: #FFFFFF !important;
            color: #000000 !important;
            border-color: {BLACK} !important;
        }}

        div.stDownloadButton > button *,
        div.stDownloadButton > button:hover *,
        div.stDownloadButton > button:focus * {{
            color: inherit !important;
        }}

        /* =====================================================
           DESPLEGABLES
           VER AUDITORÍA / VER CUARENTENA
           ===================================================== */

        [data-testid="stExpander"] details summary {{
            background-color: #FFFFFF !important;
            color: #000000 !important;
        }}

        [data-testid="stExpander"] details summary:hover,
        [data-testid="stExpander"] details[open] summary {{
            background-color: {BLACK} !important;
            color: #FFFFFF !important;
        }}

        [data-testid="stExpander"] details summary *,
        [data-testid="stExpander"] details summary:hover *,
        [data-testid="stExpander"] details[open] summary * {{
            color: inherit !important;
        }}

        /* =====================================================
           SELECTORES
           st.selectbox()
           ===================================================== */

        [data-testid="stSelectbox"] label {{
            color: #202020 !important;
        }}

        [data-testid="stSelectbox"] [data-baseweb="select"] > div {{
            background-color: #FFFFFF !important;
            border-color: #BDBDBD !important;
        }}

        [data-testid="stSelectbox"] [data-baseweb="select"] * {{
            color: #202020 !important;
        }}

        /* =====================================================
           PESTAÑAS
           st.tabs()
           ===================================================== */

        /* Pestañas de Streamlit */

        [data-testid="stTabs"] [data-testid="stTab"]:not([aria-selected="true"]),
        [data-testid="stTabs"] [data-testid="stTab"]:not([aria-selected="true"]) * {{
            color: {BLACK} !important;
        }}

        [data-testid="stTabs"] [data-testid="stTab"]:hover,
        [data-testid="stTabs"] [data-testid="stTab"]:hover * {{
            color: {DEEP_RED} !important;
        }}

        /* =====================================================
           LOGIN
           ===================================================== */

        .login-wrap {{
            max-width: 460px;
            margin: 5vh auto 0 auto;
            background: rgba(255,255,255,.06);
            padding: 30px;
            border: 1px solid rgba(255,255,255,.25);
            border-radius: 14px;
        }}

        /* Contenedor real del login en Streamlit */

        .st-key-login-page {{
            background: {BURGUNDY};
            padding: 20px;
            border-radius: 12px;
            min-height: 78vh;
        }}

        .st-key-login-page,
        .st-key-login-page * {{
            color: #fff;
        }}

        /* =====================================================
           TEXTOS SECUNDARIOS
           ===================================================== */

        .small-muted {{
            font-size: .82rem;
            color: #777;
        }}

        </style>""",
        unsafe_allow_html=True,
    )
