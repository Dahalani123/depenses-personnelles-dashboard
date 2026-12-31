import streamlit as st

from services.operations import ajouter_operation, lister_operations

TYPES = {"Dépense": "depense", "Revenu": "revenu"}
MOYENS = {"Espèces": "especes", "Wave": "wave",
          "Orange Money": "orange_money", "Carte": "carte"}


def afficher():
    st.header("Opérations")
    with st.form("nouvelle_operation"):
        type_choisi = st.selectbox("Type", list(TYPES))
        montant = st.number_input("Montant (FCFA)", min_value=0, step=500)
        categorie = st.text_input("Catégorie")
        date = st.date_input("Date")
        description = st.text_input("Description")
        moyen = st.selectbox("Moyen de paiement", list(MOYENS))
        envoyer = st.form_submit_button("Ajouter")

    if envoyer:
        try:
            ajouter_operation(TYPES[type_choisi], montant, categorie,
                              date.isoformat(), description, MOYENS[moyen])
            st.success("Opération enregistrée.")
        except ValueError as erreur:
            st.error(str(erreur))

    st.dataframe(lister_operations())