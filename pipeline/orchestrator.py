"""Orquestador de alto nivel del ETL."""
from extract.extractor import extract_file
from transform.transformer import transform_frame


def process_file(source, file_name, expected_year):
    extracted = extract_file(source, file_name=file_name)

    results = {}

    for sheet_name, frame in extracted.items():
        clean, quarantine, audit = transform_frame(
            frame,
            expected_year=expected_year,
        )
        results[sheet_name] = {
            "limpio": clean,
            "cuarentena": quarantine,
            "auditoria": audit,
        }

    if not results:
        return {
            "hojas": {},
            "hoja_principal": None,
            "validacion_cruzada": [],
        }

    main_sheet = max(
        results,
        key=lambda name: (
            len(results[name]["limpio"])
            + len(results[name]["cuarentena"])
        ),
    )

    return {
        "hojas": results,
        "hoja_principal": main_sheet,
        "validacion_cruzada": [],
    }
