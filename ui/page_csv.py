
import streamlit as st

from services.csv_io import exporter_csv, importer_csv


def afficher():
    st.header("Import et export CSV")

    st.subheader("Exporter les opérations")

    st.download_button(
        "Exporter mes opérations",
        exporter_csv(),
        file_name="operations.csv",
        mime="text/csv",
    )

    st.divider()

    st.subheader("Importer des opérations")

    fichier = st.file_uploader(
        "Fichier à importer",
        type="csv"
    )

    if fichier and st.button("Importer"):
        try:
            ajoutees, erreurs = importer_csv(fichier)

            st.success(
                f"{ajoutees} opération(s) importée(s)."
            )

            for erreur in erreurs:
                st.warning(erreur)

        except ValueError as erreur:
            st.error(f"Fichier illisible : {erreur}")
