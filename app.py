import sqlite3

import streamlit as st

from database.connexion import creer_tables
from ui import page_budgets, page_csv, page_dashboard, page_operations 

PAGES = {"Opérations": page_operations.afficher, 
 "Budgets": page_budgets.afficher,
 "Tableau de bord": page_dashboard.afficher, 
 "CSV": page_csv.afficher}

try:
    creer_tables()
    choix = st.sidebar.radio("Menu", list(PAGES))
    PAGES[choix]()
except sqlite3.Error as erreur:
    st.error(f"Erreur de base de données : {erreur}")