
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from services.operations import lister_operations
from ui.page_budgets import afficher_alertes


def afficher():
    st.header("Tableau de bord")

    donnees = pd.DataFrame(lister_operations())

    if donnees.empty:
        st.info("Aucune opération pour le moment.")
        return

    donnees["mois"] = donnees["date"].str[:7]

    mois = st.selectbox(
        "Mois",
        sorted(donnees["mois"].unique(), reverse=True)
    )

    du_mois = donnees[donnees["mois"] == mois]

    depenses = du_mois[du_mois["type"] == "depense"]
    revenus = du_mois[du_mois["type"] == "revenu"]

    solde = (
        revenus["montant"].sum()
        - depenses["montant"].sum()
    )

    st.metric("Solde du mois", f"{solde} FCFA")

    if not depenses.empty:
        st.subheader("Dépenses par catégorie")

        totaux = depenses.groupby("categorie")["montant"].sum()

        figure, axe = plt.subplots()
        axe.bar(totaux.index, totaux.values)
        axe.set_ylabel("FCFA")

        st.pyplot(figure)
        plt.close(figure)

    toutes = donnees[donnees["type"] == "depense"]

    if not toutes.empty:
        st.subheader("Évolution mensuelle des dépenses")

        par_mois = toutes.groupby("mois")["montant"].sum()

        figure, axe = plt.subplots()
        axe.plot(
            par_mois.index,
            par_mois.values,
            marker="o"
        )
        axe.set_ylabel("FCFA")

        st.pyplot(figure)
        plt.close(figure)

    st.subheader("Budgets du mois")
    afficher_alertes(mois)
