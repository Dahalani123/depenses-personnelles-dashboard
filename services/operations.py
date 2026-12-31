from database.connexion import ouvrir_connexion


def executer(requete, valeurs=()):
    connexion = ouvrir_connexion()
    try:
        with connexion:
            lignes = connexion.execute(requete, valeurs).fetchall()
        return [dict(ligne) for ligne in lignes]
    finally:
        connexion.close()


def verifier(montant, categorie):
    if montant <= 0:
        raise ValueError("Le montant doit être supérieur à 0.")
    if not categorie.strip():
        raise ValueError("La catégorie est obligatoire.")


def ajouter_operation(type_operation, montant, categorie, date,
                      description, moyen_paiement):
    verifier(montant, categorie)
    executer(
        "INSERT INTO operations (type, montant, categorie, date, "
        "description, moyen_paiement) VALUES (?, ?, ?, ?, ?, ?)",
        (type_operation, montant, categorie.strip().lower(),
         date, description, moyen_paiement),
    )


def modifier_operation(id_operation, type_operation, montant, categorie,
                       date, description, moyen_paiement):
    verifier(montant, categorie)
    executer(
        "UPDATE operations SET type = ?, montant = ?, categorie = ?, "
        "date = ?, description = ?, moyen_paiement = ? WHERE id = ?",
        (type_operation, montant, categorie.strip().lower(),
         date, description, moyen_paiement, id_operation),
    )


def supprimer_operation(id_operation):
    executer("DELETE FROM operations WHERE id = ?", (id_operation,))


def lister_operations(debut=None, fin=None, categorie=None, moyen=None):
    requete = "SELECT * FROM operations WHERE 1 = 1"
    valeurs = []
    if debut:
        requete += " AND date >= ?"
        valeurs.append(debut)
    if fin:
        requete += " AND date <= ?"
        valeurs.append(fin)
    if categorie:
        requete += " AND categorie = ?"
        valeurs.append(categorie)
    if moyen:
        requete += " AND moyen_paiement = ?"
        valeurs.append(moyen)
    return executer(requete + " ORDER BY date DESC", valeurs)