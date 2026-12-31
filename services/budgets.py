
from database.connexion import ouvrir_connexion


def enregistrer_budget(categorie, mois, montant):
    if montant <= 0 or not categorie.strip():
        raise ValueError(
            "Indiquez une catégorie et un montant positif."
        )

    connexion = ouvrir_connexion()

    try:
        with connexion:
            connexion.execute(
                """
                INSERT INTO budgets (categorie, mois, montant)
                VALUES (?, ?, ?)
                ON CONFLICT (categorie, mois)
                DO UPDATE SET montant = excluded.montant
                """,
                (categorie.strip().lower(), mois, montant),
            )
    finally:
        connexion.close()


def lister_budgets(mois):
    connexion = ouvrir_connexion()

    try:
        lignes = connexion.execute(
            """
            SELECT categorie, montant
            FROM budgets
            WHERE mois = ?
            """,
            (mois,),
        ).fetchall()

        return [dict(ligne) for ligne in lignes]

    finally:
        connexion.close()
