"""Vistas de resultados de una ejecución."""
import streamlit as st


def render_results(result, file_name, excel_exporter, json_exporter, csv_exporter):
    if not result["hojas"]:
        st.error(
            "No se encontró ninguna hoja transaccional reconocible."
        )
        return

    st.success(f"Ejecución completada sobre **{file_name}**")

    sheet_names = list(result["hojas"].keys())
    main_sheet = result["hoja_principal"]

    if len(sheet_names) > 1:
        selected_sheet = st.selectbox(
            "Hoja a visualizar/exportar",
            sheet_names,
            index=sheet_names.index(main_sheet),
        )
    else:
        selected_sheet = sheet_names[0]

    data = result["hojas"][selected_sheet]

    col1, col2, col3 = st.columns(3)
    col1.metric("Registros limpios", f"{len(data['limpio']):,}")
    col2.metric("En cuarentena", f"{len(data['cuarentena']):,}")
    col3.metric("Reglas registradas", f"{len(data['auditoria']):,}")

    st.subheader("Auditoría")
    st.dataframe(
        data["auditoria"],
        use_container_width=True,
        hide_index=True,
    )

    if len(data["cuarentena"]) > 0:
        with st.expander(
            f"⚠️ Registros en cuarentena ({len(data['cuarentena'])})"
        ):
            st.dataframe(
                data["cuarentena"],
                use_container_width=True,
                hide_index=True,
            )

    st.subheader(f"Vista previa — {selected_sheet}")
    st.dataframe(
        data["limpio"].head(50),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Descargar resultados")
    d1, d2, d3 = st.columns(3)

    d1.download_button(
        "⬇ Excel",
        data=excel_exporter(data["limpio"]),
        file_name=f"datos_limpios_{selected_sheet.replace(' ', '_')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )

    d2.download_button(
        "⬇ JSON",
        data=json_exporter(data["limpio"]),
        file_name=f"datos_limpios_{selected_sheet.replace(' ', '_')}.json",
        mime="application/json",
        use_container_width=True,
    )

    d3.download_button(
        "⬇ CSV cuarentena",
        data=csv_exporter(data["cuarentena"]),
        file_name=f"cuarentena_{selected_sheet.replace(' ', '_')}.csv",
        mime="text/csv",
        use_container_width=True,
        disabled=len(data["cuarentena"]) == 0,
    )
