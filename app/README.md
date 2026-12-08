# Présentation du Demo Day (Streamlit)

Application de présentation : « Votre prochain collègue sera-t-il une IA ? »

- **Vue présentatrice** : l'adresse de l'application. 12 étapes, boutons « Suivant » et « Précédent » en bas. Le menu `‹` en haut à gauche permet d'aller directement à une étape et de remettre les votes à zéro.
- **Vue jury** : l'adresse + `/?vote=1`, ouverte par le QR code de la première étape. Les résultats restent cachés jusqu'à l'étape 11, « Révélation du vote ».
- Les pages 1, 2 et 3 du dashboard Looker Studio sont intégrées en direct (étapes 5, 8 et 9).
- Les graphiques Plotly lisent `data/processed/` : ils suivent les chiffres du dépôt.

## Lancer en local

```bash
pip install -r app/requirements.txt
streamlit run app/streamlit_app.py
```

## Mettre en ligne (Streamlit Community Cloud, gratuit)

1. Pousser le dossier `app/` sur `main` (le dépôt doit être public, ou l'application autorisée sur le dépôt privé).
2. Aller sur https://share.streamlit.io, se connecter avec GitHub.
3. **Create app** → dépôt `marialubelecka/lewagon-final-project`, branche `main`, fichier `app/streamlit_app.py`.
4. Dans **Advanced settings**, choisir une adresse courte (par exemple `ia-vs-salaries`), puis **Deploy**.

Le QR code utilise automatiquement l'adresse de l'application.

## Le jour J

- Ouvrir l'application 10 minutes avant : une application gratuite se met en veille et met environ 30 secondes à se réveiller.
- Remettre les votes à zéro (menu `‹`) juste avant de commencer.
- Les votes sont gardés en mémoire : ne pas redémarrer l'application pendant la présentation.
