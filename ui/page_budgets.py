
import streamlit as st

from services.budgets import enregistrer_budget, lister_budgets


def afficher():
    st.header("Budgets")

    mois = st.date_input(
        "Un jour du mois voulu"
    ).strftime("%Y-%m")

    categorie = st.text_input("Catégorie")

    montant = st.number_input(
        "Budget (FCFA)",
        min_value=0,
        step=500
    )

    if st.button("Enregistrer"):
        try:
            enregistrer_budget(categorie, mois, montant)
            st.success("Budget enregistré.")

        except ValueError as erreur:
            st.error(str(erreur))

    st.dataframe(lister_budgets(mois))
