import datetime

import streamlit as st

from services.operations import (ajouter_operation, lister_operations,
                                 modifier_operation, supprimer_operation)

TYPES = {"Dépense": "depense", "Revenu": "revenu"}
MOYENS = {"Espèces": "especes", "Wave": "wave",
          "Orange Money": "orange_money", "Carte": "carte"}


def afficher():
    st.header("Opérations")
    if "message" in st.session_state:
        st.success(st.session_state.pop("message"))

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

    modifier_ou_supprimer()
    filtrer()


def modifier_ou_supprimer():
    operations = lister_operations()
    if not operations:
        return

    st.subheader("Modifier ou supprimer")
    par_id = {op["id"]: op for op in operations}
    numero = st.selectbox(
        "Opération",
        list(par_id),
        format_func=lambda i: (f"n°{i} - {par_id[i]['date']} - "
                               f"{par_id[i]['categorie']} - "
                               f"{par_id[i]['montant']} FCFA"),
    )
    op = par_id[numero]

    with st.form(f"modification_{numero}"):
        type_choisi = st.selectbox(
            "Type", list(TYPES),
            index=list(TYPES.values()).index(op["type"]),
            key=f"type_{numero}")
        montant = st.number_input(
            "Montant (FCFA)", min_value=0, value=op["montant"],
            key=f"montant_{numero}")
        categorie = st.text_input(
            "Catégorie", op["categorie"], key=f"categorie_{numero}")
        date = st.date_input(
            "Date", datetime.date.fromisoformat(op["date"]),
            key=f"date_{numero}")
        description = st.text_input(
            "Description", op["description"] or "",
            key=f"description_{numero}")
        moyen = st.selectbox(
            "Moyen de paiement", list(MOYENS),
            index=list(MOYENS.values()).index(op["moyen_paiement"]),
            key=f"moyen_{numero}")
        confirmer = st.checkbox("Je confirme la suppression",
                                key=f"confirmer_{numero}")
        modifier = st.form_submit_button("Modifier")
        supprimer = st.form_submit_button("Supprimer")

    if modifier:
        try:
            modifier_operation(numero, TYPES[type_choisi], montant,
                               categorie, date.isoformat(), description,
                               MOYENS[moyen])
            st.session_state["message"] = "Opération modifiée."
            st.rerun()
        except ValueError as erreur:
            st.error(str(erreur))

    if supprimer:
        if confirmer:
            supprimer_operation(numero)
            st.session_state["message"] = "Opération supprimée."
            st.rerun()
        else:
            st.warning("Cochez la case de confirmation.")


def filtrer():
    st.subheader("Liste et filtres")
    debut, fin = None, None
    if st.checkbox("Filtrer par période"):
        debut = st.date_input("Du").isoformat()
        fin = st.date_input("Au").isoformat()

    categories = sorted({op["categorie"] for op in lister_operations()})
    categorie = st.selectbox("Filtrer par catégorie",
                             ["Toutes"] + categories)
    moyen = st.selectbox("Filtrer par moyen de paiement",
                         ["Tous"] + list(MOYENS))

    resultats = lister_operations(
        debut,
        fin,
        None if categorie == "Toutes" else categorie,
        MOYENS.get(moyen),
    )
    if resultats:
        st.dataframe(resultats)
    else:
        st.info("Aucune opération à afficher.")