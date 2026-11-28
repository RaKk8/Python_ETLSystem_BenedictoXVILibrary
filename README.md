# Segundo prototipo ETL — Biblioteca UPB

Aplicación web en Streamlit para cargar consolidaciones de uso de recursos de biblioteca en Excel, normalizar sus datos y separar los registros que requieren revisión.

> **Estado:** prototipo. El acceso es demostrativo y no hay persistencia en PostgreSQL.

## Funcionalidades

- Carga archivos `.xlsx` con una o varias hojas transaccionales.
- Detecta encabezados y mapea nombres de columnas del Excel a un esquema canónico.
- Normaliza texto, valores nulos, codificación, sedes y nombres de escuelas.
- Ajusta el año del período al año esperado y convierte métricas numéricas.
- Separa registros limpios y en cuarentena, con una auditoría de las reglas aplicadas.
- Muestra resultados, historial de ejecuciones de la sesión y datos en cuarentena.
- Permite descargar datos limpios en Excel o JSON y registros en cuarentena en CSV.

## Archivo de entrada

El archivo debe ser un libro de Excel `.xlsx`. La aplicación busca la fila de encabezados entre las primeras diez filas de cada hoja y procesa hojas con encabezados reconocibles. Las hojas cuyo nombre comienza con `Cifras` se omiten.

Se requieren estas columnas; se aceptan los nombres indicados:

| Columna canónica | Nombre(s) aceptado(s) |
| --- | --- |
| `recurso` | `Recurso electrónico` o `Recurso` |
| `sede` | `Sede` |
| `periodo_raw` | `MES` o `Mes de uso` |
| `sesiones` | `Sesiones` |
| `busquedas` | `Búsquedas` |
| `descargas` | `Descargas` |

También se reconocen columnas opcionales como `Año`, `Escuela`, `Carrera`, `Tipo de usuario`, `Perfil de usuario`, `Usuarios únicos sesiones`, `Usuarios únicos búsquedas`, `Usuarios únicos descargas` y `Total`. Los encabezados opcionales deben coincidir con una de las variantes definidas en el proyecto.

Los registros se envían a cuarentena cuando el período no puede interpretarse o cuando el total no coincide con la suma de sesiones, búsquedas y descargas (si la columna `Total` está disponible).

## Requisitos

- Python instalado y disponible como `python` o `python3`.
- Dependencias indicadas en [`segundo_prototipo/requirements.txt`](segundo_prototipo/requirements.txt).

## Ejecución en Windows

Desde la carpeta raíz del repositorio, abre PowerShell y ejecuta:

```powershell
cd .\segundo_prototipo
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Abre la URL local que indique Streamlit, normalmente `http://localhost:8501`.

## Ejecución en macOS o Linux

Desde la carpeta raíz del repositorio:

```bash
cd segundo_prototipo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Acceso demostrativo

- **Usuario:** `admin`
- **Contraseña:** `upb2026`

Estas credenciales están incluidas en el código únicamente para facilitar la prueba del prototipo. No son un mecanismo de autenticación seguro; no expongas una instancia accesible públicamente con estas credenciales.

## Datos y limitaciones

- Las ejecuciones y el historial se mantienen en memoria durante la sesión actual de Streamlit; no se guardan en una base de datos.
- La persistencia en PostgreSQL aún no está implementada.
- La vista del proceso muestra el estado conocido de la última ejecución; no es un monitor en tiempo real.
- Los datos cargados deben revisarse antes de usarse como fuente definitiva.

## Pruebas

Las pruebas están en `segundo_prototipo/tests/`. Para ejecutarlas, instala `pytest` en el entorno virtual y corre:

```bash
python -m pip install pytest
python -m pytest
```

## Estructura del proyecto

```text
segundo_prototipo/
├── app.py                 # Punto de entrada de Streamlit
├── config/                # Esquema, catálogos y configuración
├── extract/               # Lectura y detección de hojas/encabezados Excel
├── transform/             # Reglas de normalización y validación
├── pipeline/              # Orquestación de extracción y transformación
├── load/                  # Exportación a Excel, JSON y CSV
├── shared/                # Constantes compartidas
├── ui/                    # Vistas, navegación y tema de la aplicación
├── tests/                 # Pruebas automatizadas
└── requirements.txt       # Dependencias de ejecución
```