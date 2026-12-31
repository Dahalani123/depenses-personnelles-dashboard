

import sqlite3
from pathlib import Path

CHEMIN_BASE = Path(__file__).resolve().parent.parent / "depenses.db"


def ouvrir_connexion():
    connexion = sqlite3.connect(CHEMIN_BASE)
    connexion.row_factory = sqlite3.Row
    return connexion


def creer_tables():
    connexion = ouvrir_connexion()

    try:
        with connexion:
            connexion.execute("""
                CREATE TABLE IF NOT EXISTS operations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL CHECK (type IN ('depense', 'revenu')),
                    montant INTEGER NOT NULL CHECK (montant > 0),
                    categorie TEXT NOT NULL,
                    date TEXT NOT NULL,
                    description TEXT,
                    moyen_paiement TEXT NOT NULL CHECK (
                        moyen_paiement IN (
                            'especes', 'wave', 'orange_money', 'carte'
                        )
                    )
                )
            """)

            connexion.execute("""
                CREATE TABLE IF NOT EXISTS budgets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    categorie TEXT NOT NULL,
                    mois TEXT NOT NULL,
                    montant INTEGER NOT NULL CHECK (montant > 0),
                    UNIQUE (categorie, mois)
                )
            """)

    finally:
        connexion.close()


if __name__ == "__main__":
    try:
        creer_tables()
        print("Base créée avec succès.")
    except sqlite3.Error as erreur:
        print(f"Erreur de base de données : {erreur}")
