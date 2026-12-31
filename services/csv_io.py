
import datetime

import pandas as pd

from services.operations import ajouter_operation, lister_operations


COLONNES = [
    "type",
    "montant",
    "categorie",
    "date",
    "description",
    "moyen_paiement",
]

MOYENS_VALIDES = [
    "especes",
    "wave",
    "orange_money",
    "carte",
]


def exporter_csv():
    donnees = pd.DataFrame(
        lister_operations(),
        columns=COLONNES
    )

    return donnees.to_csv(
        index=False,
        sep=";"
    ).encode("utf-8-sig")


def importer_csv(fichier):
    donnees = pd.read_csv(
        fichier,
        sep=";",
        dtype=str,
        keep_default_na=False,
        encoding="utf-8-sig"
    )

    manquantes = set(COLONNES) - set(donnees.columns)

    if manquantes:
        raise ValueError(
            f"Colonnes manquantes : {', '.join(manquantes)}"
        )

    ajoutees = 0
    erreurs = []

    for numero, ligne in enumerate(
        donnees.to_dict("records"),
        start=2
    ):
        try:
            if ligne["type"] not in ["depense", "revenu"]:
                raise ValueError("type inconnu")

            if ligne["moyen_paiement"] not in MOYENS_VALIDES:
                raise ValueError("moyen de paiement inconnu")

            datetime.date.fromisoformat(ligne["date"])

            ajouter_operation(
                ligne["type"],
                int(ligne["montant"]),
                ligne["categorie"],
                ligne["date"],
                ligne["description"],
                ligne["moyen_paiement"]
            )

            ajoutees += 1

        except ValueError as erreur:
            erreurs.append(f"Ligne {numero} : {erreur}")

    return ajoutees, erreurs
