
"""Login demostrativo. No representa autenticación segura de producción."""
import streamlit as st
from ui.components.branding import render_shield

DEMO_USERNAME = "admin"
DEMO_PASSWORD = "upb2026"


def render_login():
    left, center, right = st.columns([1, 1.2, 1])

    with center:
        # Contenedor real de Streamlit para evitar el bloque rojo vacío
        with st.container(key="login-page"):


# Encabezado del login centrado
            st.markdown(
                """
                <div style="display:flex; flex-direction:column;
                            align-items:center; justify-content:center;
                            text-align:center; width:100%;">
                """,
                unsafe_allow_html=True
            )

            render_shield(82)

            st.markdown(
                """
                <h2 style="color:white; margin-bottom:4px; text-align:center;">
                    ETL Biblioteca UPB
                </h2>
                <p style="color:#f2dddd; margin-top:0; text-align:center;">
                    Acceso al workspace
                </p>
                """,
                unsafe_allow_html=True
            )


            st.markdown("</div>", unsafe_allow_html=True)

            with st.form("demo_login_form"):
                username = st.text_input(
                    "Usuario",
                    placeholder="USERNAME"
                )

                password = st.text_input(
                    "Contraseña",
                    type="password",
                    placeholder="PASSWORD"
                )

                submitted = st.form_submit_button(
                    "LOGIN",
                    type="primary",
                    use_container_width=True
                )

            if submitted:
                if (
                    username.strip() == DEMO_USERNAME
                    and password == DEMO_PASSWORD
                ):
                    st.session_state["authenticated"] = True
                    st.session_state["current_user"] = {
                        "username": DEMO_USERNAME,
                        "role": "Administrador"
                    }
                    st.session_state["active_view"] = (
                        "Load File / Execute Pipeline"
                    )
                    st.rerun()
                else:
                    st.error(
                        "Credenciales de demostración incorrectas."
                    )

            st.markdown(
                "<hr style='border-color:#ffffff55'>",
                unsafe_allow_html=True
            )

            st.caption(
                "Acceso demostrativo para desarrollo. "
                
            )

            st.code(
                f"Usuario: {DEMO_USERNAME}\n"
                f"Contraseña: {DEMO_PASSWORD}",
                language=None
            )
