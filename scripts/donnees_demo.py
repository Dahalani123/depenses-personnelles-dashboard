import datetime
import sqlite3

from database.connexion import creer_tables
from services.budgets import enregistrer_budget
from services.operations import ajouter_operation, lister_operations


def charger():
    creer_tables()
    if lister_operations():
        print("La base contient déjà des données : rien n'a été ajouté.")
        return

    aujourdhui = datetime.date.today()
    for recul in [0, 31, 62]:
        date = (aujourdhui - datetime.timedelta(days=recul)).isoformat()
        ajouter_operation("revenu", 60000, "bourse", date,
                          "Bourse", "orange_money")
        ajouter_operation("depense", 8000 + recul * 50, "transport", date,
                          "Bus", "especes")
        ajouter_operation("depense", 20000, "nourriture", date,
                          "Repas", "wave")
        ajouter_operation("depense", 5000, "téléphone", date,
                          "Crédit", "wave")

    mois = aujourdhui.strftime("%Y-%m")
    enregistrer_budget("transport", mois, 5000)
    enregistrer_budget("nourriture", mois, 30000)
    print("Données de démonstration chargées.")


if __name__ == "__main__":
    try:
        charger()
    except sqlite3.Error as erreur:
        print(f"Erreur de base de données : {erreur}")