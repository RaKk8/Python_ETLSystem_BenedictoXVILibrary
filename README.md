# Segundo prototipo — Sistema ETL Biblioteca Benedicto XVI

Refactorización del primer prototipo manteniendo inicialmente el mismo stack:
Python, Streamlit, pandas y openpyxl.

## Principios

- Separación de responsabilidades.
- Dependencias dirigidas hacia módulos de nivel superior mediante interfaces claras.
- Configuración separada de la lógica.
- Catálogos separados de los algoritmos.
- Reglas de transformación independientes y registrables.
- Vistas Streamlit separadas de la lógica de aplicación.
- Preparación para PostgreSQL en la capa Load.
- Preparación para una arquitectura cliente-servidor.

## Arquitectura conceptual

```text
Navegador (cliente)
        |
        v
Streamlit / UI (servidor de aplicación)
        |
        v
Application / Pipeline
        |
   +----+----+----------------+
   |         |                |
 Extract   Transform         Load
   |         |                |
   v         v                v
 Excel    DataFrames      PostgreSQL (futura)
```

## Ejecutar

```bash
pip install -r requirements.txt
streamlit run app.py
```
