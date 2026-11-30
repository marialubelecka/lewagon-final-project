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
DEVISE_SALAIRES = None          # Salary.csv n'a pas de devise : "USD" ?
TAUX_CONVERSION_EUR = None      # si on convertit en euros (source + date)
TAUX_CHARGES_EMPLOYEUR = None   # ex. 0.45 pour 45 % (source : URSSAF)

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
