# L'IA est-elle rentable pour remplacer ou assister certains métiers ?

Projet final – Le Wagon Data Analytics, batch #2385 (Lille).
Équipe : Clarisse Deberdt, Elise Bianco, Maria Lubelecka, Océane Bindzi.

## Liens

- **Présentation interactive (Streamlit)** : https://ia-vs-salaries.streamlit.app (vote du jury par QR code : `?vote=1`)
- **Dashboard Looker Studio** : https://lookerstudio.google.com/reporting/15d119c3-3b04-4cd0-892a-6e436af2c028
- **Code de la présentation** : `app/` (voir `app/README.md`)

## La question

Pour une entreprise, l'IA est-elle rentable pour **remplacer ou assister** un **développeur**, un **vendeur junior** et une **réceptionniste**, une fois pris en compte son coût réel et la qualité de son travail ?

### Ce que veut dire « rentable »

```
Gain annuel = (part du poste × facteur qualité × coût humain chargé)
            − (licence IA + supervision × coût humain chargé)
```

L'IA est rentable si le gain annuel est positif.

- **Coût humain chargé** = salaire annuel (BLS) × (1 + charges employeur)
- **Part du poste** : 100 % quand l'IA remplace (vente, accueil) ; le temps gagné quand elle assiste (développeur : 21 %)
- **Supervision** : part d'un temps plein gardée pour gérer ce que l'IA ne sait pas faire
- **Facteur qualité** : valeur du travail de l'IA par rapport à un humain (1 = même qualité)

Trois verdicts : ✅ rentable même en scénario pessimiste · ⚠️ rentable sous conditions · ❌ pas rentable.

Résultat clé : la **qualité minimale** dont l'IA a besoin pour rester rentable
= coût total de l'IA ÷ (part du poste × coût humain).

## Pipeline

```
Sources officielles ──▶ data/raw/ (GitHub) ──▶ BigQuery `raw` ──▶ dbt staging ──▶ dbt intermediate ──▶ dbt marts ──▶ Looker Studio
                                                   ▲
Hypothèses (prix IA, supervision, qualité) ── dbt seeds
```

- **BigQuery** : projet `western-trees-511409-j4`, dataset `raw`, région **EU** (4 tables brutes, chargées le 2/12/2026 avec `notebooks/00_chargement_bigquery.ipynb`)
- **dbt** : projet dans `dbt_ia_metiers/`. Catalogue des tables brutes dans `models/staging/_sources.yml`, hypothèses en seeds (`seeds/hyp_*.csv`)
- **Visualisation** : Looker Studio

## Organisation du repo

```
data/
  raw/           données d'origine (on ne les modifie jamais)
  processed/     fichiers produits par les notebooks
dbt_ia_metiers/
  models/staging/       nettoyage et typage des 4 tables brutes (+ _sources.yml = catalogue)
  models/intermediate/  jointure des sources par code métier SOC
  models/marts/         tables finales pour Looker Studio
  seeds/                hypothèses du modèle (prix IA, supervision, qualité)
notebooks/
  00_chargement_bigquery.ipynb  Maria – préparation et chargement des données brutes dans BigQuery
  01_nettoyage.ipynb       Clarisse – table de base des 3 métiers, coût humain, théorie vs réalité
  02_cout_ia.ipynb         Maria – grille de prix IA, supervision
  03_modele_cout.ipynb     Elise – gain annuel, qualité minimale, verdict par métier
  04_sensibilite.ipynb     Océane – sensibilité sur 4 variables
hypotheses.py    TOUTES les hypothèses chiffrées, au même endroit
dashboard/       exports et captures du dashboard
slides/          présentation du Demo Day
```

Chaque notebook a une seule propriétaire : on évite ainsi les conflits Git sur les fichiers `.ipynb`.

### Fichiers produits

| Fichier | Produit par | Contenu |
|---|---|---|
| `data/processed/base_metiers.csv` | 01 | 3 métiers : codes SOC, risque d'automatisation, exposition IA, emploi US, salaires et coût humain (P10 / médian / P90, $ et €) |
| `data/processed/prix_ia.csv`, `cout_ia.csv` | 02 | outil IA par métier, coût annuel bas / haut, supervision |

## Lancer le projet

```bash
git clone https://github.com/marialubelecka/lewagon-final-project.git
cd lewagon-final-project
pip install -r requirements.txt
jupyter notebook
```

Lancer les notebooks dans l'ordre 01 → 04 (« Restart Kernel and Run All »).

## Règles Git de l'équipe

1. Avant de travailler : `git checkout main`, `git pull`, `git checkout <ta-branche>`, `git merge main`
2. Une branche par personne (ex. `maria-cout-ia`)
3. Commits courts et clairs : `git add .` puis `git commit -m "ajoute la grille de prix IA"`
4. `git push origin <ta-branche>`, puis ouvrir une Pull Request sur GitHub
5. Le binôme relit, puis on merge dans `main`

Binômes : Elise ↔ Maria, Clarisse ↔ Océane.

## Sources

### Données (`data/raw/`)

| Fichier | Source | Utilisation |
|---|---|---|
| `bls_oews_national_2025.xlsx` | BLS, Occupational Employment and Wage Statistics, mai 2025 (codes SOC 2018) | emploi US, salaires annuels P10 / médian / P90 |
| `automation_data_by_state.csv` | Frey & Osborne (2013), *The Future of Employment* (codes SOC 2010) | probabilité théorique d'automatisation |
| `job_exposure.csv` | Anthropic Economic Index : exposition observée à l'IA (codes SOC 2018) | part des tâches où l'IA est réellement utilisée |
| `soc_2010_to_2018.xlsx` | BLS, table de passage SOC 2010 → 2018 | correspondance des codes métiers |

Charges employeur : BLS, Employer Costs for Employee Compensation, juin 2026 (salaires = 70 % du coût employeur → charges ≈ 43 %).

### Études utilisées dans le calcul

| Étude | Chiffre | Utilisation |
|---|---|---|
| NP Digital 2025 (21 806 conversations, 13 entreprises) | satisfaction IA 62 % vs humain 87 % → 0,71 | facteur qualité réceptionniste 0,71, vente 0,6 |
| Google 2024 (96 ingénieurs) | +21 % de vitesse | gain central du développeur |
| Tidio | 50 % de résolution garantie | supervision vente jusqu'à 50 % |
| Smith.ai | 20 à 40 appels/jour | volume d'une réceptionniste, prix IA à 3 588 – 6 000 $/an |

### Études citées ou utilisées comme bornes

| Étude | Chiffre | Utilisation |
|---|---|---|
| METR 2025 | −19 % (développeurs expérimentés plus lents) | borne basse de la sensibilité |
| Peng 2023 (GitHub Copilot) | −55,8 % de temps | borne haute (conditions de labo) |
| DORA 2024 | −7,2 % de stabilité | slide limites |
| Brynjolfsson et al. (5 172 agents) | +14 %, +34 % pour les débutants | argument « assister le vendeur junior » |
| Journal of Interactive Marketing 2026 | qualitatif | IA meilleure sur le transactionnel, humain sur le relationnel |

### Prix IA et réglementation

- GitHub Copilot (docs.github.com), Tidio Lyro, réceptionnistes IA (voir `prix_ia.csv`)
- Règlement (UE) 2024/1689 sur l'IA (AI Act), eur-lex.europa.eu

## Limites

- Données **américaines** (salaires, charges) : pas de données françaises
- La vente est le métier où les preuves sont les plus faibles (études sur le service client par chat, pas la vente en magasin)
- NP Digital est une agence marketing : analyse sectorielle, pas une étude universitaire
- Les études mesurent des tâches, pas des métiers entiers : 21 % de gain est un maximum pour le développeur
- Prix qui changent vite, coûts cachés (intégration, erreurs) non comptés → fourchettes plutôt qu'une valeur unique

## Résultats

Montants en dollars par an. Coût salarié = salaire médian BLS 2025 + 43 % de charges. Pire scénario = supervision à 50 % et développeur 19 % plus lent (METR 2025).

| Métier | Coût salarié | Licence IA | Supervision | Gain central | Pire scénario | Verdict |
|---|---|---|---|---|---|---|
| Réceptionniste | 54 354 $ | 6 000 $ | 5 435 $ (10 %) | +27 156 $ | +5 414 $ | Rentable |
| Vendeur junior | 50 636 $ | 3 830 $ | 12 659 $ (25 %) | +13 893 $ | +1 234 $ | Fragile |
| Développeur | 194 451 $ | 468 $ | 0 $ | +40 367 $ | −37 414 $ | Selon le gain de temps |

Ce qu'on retient :
- **Le vrai coût de l'IA, ce n'est pas la licence, c'est l'humain qui la surveille.** Pour le vendeur junior, la supervision pèse 77 % du coût de l'IA.
- **Réceptionniste** : seul métier rentable dans tous les scénarios.
- **Vendeur junior** : rentable mais fragile. Il ne l'est plus au-delà de 52 % de supervision ou sous une qualité de 0,33.
- **Développeur** : le résultat dépend entièrement du temps réellement gagné, de −19 % (METR, étude indépendante) à +21 % (Google). D'où notre conseil : équiper, puis mesurer.
- **Théorie vs réalité** : sur 665 métiers, aucun lien entre le risque prédit en 2013 et l'usage réel de l'IA en 2026 (corrélation −0,14). L'IA touche les métiers du langage, pas les métiers manuels (industrie : 82 % de risque prédit, 1 % des tâches faites avec l'IA).

## Sources

- **Salaires** : BLS OEWS, mai 2025 ; charges employeur : BLS ECEC
- **Risque d'automatisation 2013** : Frey & Osborne, *The Future of Employment*
- **Usage réel de l'IA 2026** : Anthropic Economic Index (mesure l'usage de Claude uniquement)
- **Correspondance des codes métiers** : BLS SOC crosswalk 2010 → 2018
- **Prix des outils IA** : prix publics vérifiés le 30/11/2026
- **Qualité** : NP Digital (62 % de clients satisfaits avec une IA contre 87 % avec un humain)
- **Productivité** : METR 2025 (−19 %), Google 2024 (+21 %), Brynjolfsson et al. 2023 (+34 % pour les débutants assistés)

## Limites

- Données américaines : en France, les montants changent, mais la logique reste la même.
- Supervision et qualité sont des estimations : c'est pour ça que le dashboard a un simulateur.
- Le gain est un maximum : formation, intégration, coût des erreurs de l'IA et charge mentale ne sont pas comptés.
- Vue sur un an.
