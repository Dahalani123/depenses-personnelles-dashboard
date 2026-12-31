import sqlite3

import streamlit as st

from database.connexion import creer_tables
from ui import page_operations

try:
    creer_tables()
    page_operations.afficher()
except sqlite3.Error as erreur:
    st.error(f"Erreur de base de données : {erreur}")