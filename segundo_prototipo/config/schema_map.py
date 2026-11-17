"""Catálogo canónico de nombres de columnas.

Este archivo es configuración del esquema, no lógica de extracción.
Agregar una variante de columna no debe requerir modificar extract.py.
"""

SCHEMA_MAP = {
    # Recurso
    "Recurso electrónico": "recurso",
    "Recurso": "recurso",

    # Año
    "Año": "anio",

    # Contexto académico
    "Escuela": "escuela",
    "Carrera": "carrera",

    # Usuario
    "Tipo de usuario": "tipo_usuario",
    "Tipo de Usuario": "tipo_usuario",
    "Perfil de usuario": "perfil_usuario",
    "Perfil de Usuario": "perfil_usuario",

    # Ubicación
    "Sede": "sede",

    # Métricas
    "Sesiones": "sesiones",
    "Usuarios únicos sesiones": "usuarios_unicos_sesiones",
    "U. únicos por sesión": "usuarios_unicos_sesiones",
    "Búsquedas": "busquedas",
    "Usuarios únicos búsquedas": "usuarios_unicos_busquedas",
    "U. únicos por búsqueda": "usuarios_unicos_busquedas",
    "Descargas": "descargas",
    "Usuarios únicos descargas": "usuarios_unicos_descargas",
    "U. únicos por descarga": "usuarios_unicos_descargas",
    "Total": "total",

    # Período
    "MES": "periodo_raw",
    "Mes de uso": "periodo_raw",
}

MINIMUM_COLUMNS = {
    "recurso",
    "sede",
    "periodo_raw",
    "sesiones",
    "busquedas",
    "descargas",
}

IGNORED_SHEET_PREFIXES = ("Cifras",)
