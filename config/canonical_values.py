"""Catálogos de valores canónicos.

Los catálogos son datos de configuración. Las funciones de transformación
consumen estos diccionarios, pero no los definen.
"""

SEDE_CANONICA = {
    "MEDELLIN": "Medellín",
    "MEDELLÍN": "Medellín",
    "Medellin": "Medellín",
    "Medellín": "Medellín",
    "BUCARAMANGA": "Bucaramanga",
    "Bucaramanga": "Bucaramanga",
    "MONTERIA": "Montería",
    "Monteria": "Montería",
    "Montería": "Montería",
    "PALMIRA": "Palmira",
    "Palmira": "Palmira",
    "BOGOTA": "Bogotá",
    "BOGOTÁ": "Bogotá",
    "Bogotá": "Bogotá",
    "Bogota": "Bogotá",
    "CLINICA": "Clínica",
    "Clínica": "Clínica",
    "VIRTUAL": "Virtual",
    "Virtual": "Virtual",
    "ANONIMO": "Anónimo",
    "Anónimo": "Anónimo",
}

# Excepciones conocidas para Escuela.
# Se ampliará con valores reales validados contra los datos de la biblioteca.
ESCUELA_CANONICA = {
    "ADMINISTRACION": "Administración",
    "ADMINISTRACIÓN": "Administración",

    "Ciencias Estratégicas-pal": "Ciencias Estratégicas-Pal",

    "Derecho Ciencias Politicas-Med": "Derecho Ciencias Políticas-Med",

    "Ingenieria Palmira-pal": "Ingeniería Palmira-Pal",

    "Ingenieria-Med": "Ingeniería-Med",

    "Escuela de ciencias sociales": "Escuela de Ciencias Sociales",
}

TEXTUAL_NULLS = {"none", "n/a", "na", "null", "-", "", "nan"}

MONTHS_ES = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12,
}
