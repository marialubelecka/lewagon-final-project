"""
Toutes les hypothèses chiffrées du projet, au même endroit.

Dans un notebook :
    from hypotheses import *

Règle : on change une valeur ICI, jamais en dur dans un notebook.
Les valeurs à None sont à trancher en équipe (au plus tard jeudi 3/12).
"""

# --- Métiers étudiés ------------------------------------------------------
METIERS = ["Développeur", "Ventes junior", "Réceptionniste"]

# --- Coût humain ----------------------------------------------------------
DEVISE_SALAIRES = "USD"         # BLS OEWS mai 2025 : salaires annuels bruts en dollars US
TAUX_CONVERSION_EUR = 1 / 1.10  # 1 $ = 0,91 € (1 € ≈ 1,10 $, Banque de France, nov. 2026)

# Charges employeur = avantages sociaux / salaire (BLS ECEC, privé, juin 2026)
# Salaires = 70,0 % du coût employeur -> 30,0 / 70,0 = 0,429
TAUX_CHARGES_EMPLOYEUR = 0.43

# Salaire retenu par métier (colonnes de base_metiers.csv)
# Ventes junior : P10 = proxy d'un junior ? À trancher en équipe
SALAIRE_RETENU = {
    "Développeur": "salaire_median_usd",
    "Ventes junior": "salaire_median_usd",
    "Réceptionniste": "salaire_median_usd",
}

# --- Coût IA (par an et par métier) -----------------------------------------
# Licence annuelle en euros, prix public. Indiquer la source en commentaire.
LICENCE_IA_ANNUELLE = {
    "Développeur": None,        # GitHub Copilot ?
    "Ventes junior": None,      # ChatGPT Business ou outil de prospection ?
    "Réceptionniste": None,     # agent vocal ou chatbot d'accueil ?
}

# Part d'un temps plein nécessaire pour superviser l'IA (0.10 = 10 %)
PART_SUPERVISION = {
    "Développeur": None,
    "Ventes junior": None,
    "Réceptionniste": None,
}

# Part du poste que l'IA remplace vraiment (1.0 = poste entier)
PART_POSTE_REMPLACEE = {
    "Développeur": None,
    "Ventes junior": None,
    "Réceptionniste": None,
}

# --- Analyse de sensibilité -------------------------------------------------
PLAGE_SUPERVISION = [0.10, 0.25, 0.50]   # valeurs testées dans 04_sensibilite
