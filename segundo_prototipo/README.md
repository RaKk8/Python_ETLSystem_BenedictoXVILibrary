# Segundo Prototipo — ETL Biblioteca UPB

Frontend modular en Streamlit bajo arquitectura cliente-servidor: navegador → Streamlit → lógica ETL. PostgreSQL está previsto arquitectónicamente, pero no se conecta en esta entrega.

## Ejecutar en Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Abrir la URL local que indique Streamlit (normalmente `http://localhost:8501`).

## Login demostrativo

- Usuario: `admin`
- Contraseña: `upb2026`

Estas credenciales son exclusivamente para el prototipo y no constituyen autenticación de producción.

## Vistas

- Load File / Execute Pipeline: cargar Excel, seleccionar año y ejecutar ETL.
- View Process: estado conocido de las etapas; no es monitor en tiempo real.
- Data Results: datos limpios, auditoría y exportaciones.
- Execution History: ejecuciones y contenido disponible durante la sesión actual.
- Quarantine: consulta y descarga de registros en cuarentena.

El historial no es persistente. La autenticación real, PostgreSQL, dashboards analíticos, edición de cuarentena y monitorización en tiempo real quedan fuera de esta entrega.
