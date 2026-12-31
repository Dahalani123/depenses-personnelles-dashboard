from database.connexion import ouvrir_connexion


def ajouter_operation(type_operation, montant, categorie, date,
                      description, moyen_paiement):
    if montant <= 0:
        raise ValueError("Le montant doit être supérieur à 0.")
    if not categorie.strip():
        raise ValueError("La catégorie est obligatoire.")

    connexion = ouvrir_connexion()
    try:
        with connexion:
            connexion.execute(
                "INSERT INTO operations (type, montant, categorie, date, "
                "description, moyen_paiement) VALUES (?, ?, ?, ?, ?, ?)",
                (type_operation, montant, categorie.strip().lower(),
                 date, description, moyen_paiement),
            )
    finally:
        connexion.close()


def lister_operations():
    connexion = ouvrir_connexion()
    try:
        lignes = connexion.execute(
            "SELECT * FROM operations ORDER BY date DESC"
        ).fetchall()
        return [dict(ligne) for ligne in lignes]
    finally:
        connexion.close()