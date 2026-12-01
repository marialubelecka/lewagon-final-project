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

# --- Coût IA (par an et par métier, en dollars US) ------------------------
# Prix publics vérifiés le 30/11/2026 (sources dans notebooks/02_cout_ia.ipynb)
LICENCE_IA_ANNUELLE_BAS = {
    "Développeur": 228,        # GitHub Copilot Business, 19 $/mois
    "Ventes junior": 390,      # Tidio Lyro, 32,50 $/mois (50 conversations)
    "Réceptionniste": 3588,    # Upfirst Scale, 299 $/mois (600 appels)
}
LICENCE_IA_ANNUELLE_HAUT = {
    "Développeur": 468,        # GitHub Copilot Enterprise, 39 $/mois
    "Ventes junior": 3830,     # Tidio Growth + Lyro, ~2 000 conversations
    "Réceptionniste": 6000,    # réceptionniste IA haut de gamme, 500 $/mois
}

# Volume d'une réceptionniste : 20 à 40 appels/jour (Smith.ai) -> 30 x 21 jours
APPELS_PAR_MOIS_RECEPTIONNISTE = 630

# Part d'un temps plein nécessaire pour superviser l'IA (0.10 = 10 %)
# Payée au coût du métier remplacé
SUPERVISION_BASE = "cout_humain_usd"
PART_SUPERVISION = {
    "Développeur": 0.0,        # l'IA assiste, le développeur reste
    "Ventes junior": 0.25,     # Tidio garantit 50 % de résolution -> testé jusqu'à 50 %
    "Réceptionniste": 0.10,    # 60-80 % d'appels répétitifs -> testé jusqu'à 40 %
}

# Part du poste prise en charge par l'IA (1.0 = poste entier)
# Développeur : temps gagné, Google 2024 (+21 %) https://arxiv.org/abs/2410.12944
PART_POSTE_REMPLACEE = {
    "Développeur": 0.21,
    "Ventes junior": 1.0,
    "Réceptionniste": 1.0,
}

# Facteur qualité IA vs humain (1 = même qualité)
# NP Digital 2025 : satisfaction IA 62 % vs humain 87 % -> 0,71
# https://neilpatel.com/marketing-stats/ai-vs-human-chatbots-satisfaction/
FACTEUR_QUALITE = {
    "Développeur": 1.0,        # qualité déjà incluse dans le gain de productivité
    "Ventes junior": 0.6,      # plus bas : travail relationnel (J. of Interactive Marketing 2026)
    "Réceptionniste": 0.71,
}

# --- Analyse de sensibilité -------------------------------------------------
PLAGE_SUPERVISION = [0.10, 0.25, 0.50]
PLAGE_QUALITE = [0.5, 0.6, 0.71, 0.8, 1.0]
PLAGE_GAIN_DEV = [-0.19, 0.21, 0.56]   # METR 2025, Google 2024, Peng 2023