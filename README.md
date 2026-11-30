# Est-il rentable de remplacer certains métiers par l'IA ?

Projet final – Le Wagon Data Analytics, batch #2385 (Lille).
Équipe : Clarisse, Elise, Maria, Océane.

## La question

Pour trois métiers (**développeur**, **ventes junior**, **réceptionniste**), le coût annuel d'une solution IA est-il inférieur au coût annuel d'un salarié ?

- **Coût humain** = salaire médian (Salary.csv) × (1 + charges employeur)
- **Coût IA** = licence annuelle (prix public) + supervision humaine
- **Règle** : l'IA est rentable si son coût total est inférieur au coût humain

## Organisation du repo

```
data/
  raw/           Salary.csv d'origine (on ne le modifie jamais)
  processed/     fichiers nettoyés produits par les notebooks
notebooks/
  01_nettoyage.ipynb       Clarisse – nettoyage, regroupement des métiers, salaires médians
  02_cout_ia.ipynb         Maria – grille de prix IA, supervision
  03_modele_cout.ipynb     Elise – coût humain vs coût IA par métier
  04_sensibilite.ipynb     Océane – seuils de rentabilité selon les hypothèses
hypotheses.py    TOUTES les hypothèses chiffrées, au même endroit
dashboard/       exports et captures du dashboard
slides/          présentation du Demo Day
```

Chaque notebook a une seule propriétaire : on évite ainsi les conflits Git sur les fichiers `.ipynb`.

## Lancer le projet

```bash
git clone https://github.com/marialubelecka/lewagon-final-project.git
cd lewagon-final-project
pip install -r requirements.txt
jupyter notebook
```

Puis déposer `Salary.csv` dans `data/raw/` et lancer les notebooks dans l'ordre 01 → 04.

## Règles Git de l'équipe

1. Avant de travailler : `git pull`
2. Une branche par personne : `git checkout -b prenom-sujet` (ex. `maria-cout-ia`)
3. Commits courts et clairs : `git add .` puis `git commit -m "ajoute la grille de prix IA"`
4. `git push origin prenom-sujet`, puis ouvrir une Pull Request sur GitHub
5. Le binôme relit, puis on merge dans `main`

Binômes : Elise ↔ Maria, Clarisse ↔ Océane.

## Sources

- Données : Salary by Job Title and Country, Kaggle (amirmahdiabbootalebi)
- Prix IA : GitHub Copilot (docs.github.com), ChatGPT Business (help.openai.com)
- Réglementation : Règlement (UE) 2024/1689 sur l'IA (AI Act), eur-lex.europa.eu
