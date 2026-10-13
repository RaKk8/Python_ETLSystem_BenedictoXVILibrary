"""Punto de entrada de la aplicación web.

Segundo prototipo — ETL Biblioteca Benedicto XVI.
Este archivo solo arranca/compondrá la aplicación; no contiene lógica ETL
ni construcción detallada de vistas.
"""
from ui.app_view import render_app


if __name__ == "__main__":
    render_app()
