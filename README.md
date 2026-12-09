# Retards des trains en Suisse : octobre 2026

Analyse interactive des retards des trains en Suisse durant le mois d'octobre 2026 à partir des Ist-Daten d'[opentransportdata.swiss](https://opentransportdata.swiss/fr/cookbook/historic-and-statistics-cookbook/actual-data/) : 145 236 lignes de données agrégées par ligne et 1 280 540 par gare.

**[Voir la page interactive](https://pietro96-dev.github.io/retards-trains/)**


## Transparence sur l'usage de l'IA

Ce projet a été réalisé avec l'aide de Perplexity, notamment pour la génération du code. Mon rôle a été de :

- définir les besoins et l'objectif du projet (analyser les retards des trains en Suisse) ;
- contrôler le code généré et le corriger pour l'adapter précisément à cet objectif ;
- structurer et organiser les fichiers et les dossiers du dépôt.


## Contenu de la page

- **Vue d'ensemble** : chiffres clés et évolution journalière du réseau par type de train, avec un menu pour choisir l'indicateur.
- **Lignes** : carte de chaleur du pourcentage d'arrêts en retard selon le jour de la semaine et l'heure d'arrivée prévue, puis le top 20 des lignes les plus souvent en retard.
- **Gares** : la même analyse pour les gares.

Les graphiques sont interactifs : survol, zoom, menus déroulants et légende cliquable.

## Résultats principaux

- **Chiffres clés du réseau** : sur les 4 275 114 arrêts mesurés en octobre 2026, 271 739 ont accusé un retard d'au moins 3 minutes (soit un taux de 6,4 %) et 93 328 un retard d'au moins 5 minutes (2,2 %), représentant 3 736 080 minutes de retard cumulées.
- **Évolution temporelle** : les retards présentent des pics journaliers marqués approchant les 15 000 arrêts en retard (≥ 3 min) certains jours, et se concentrent principalement en fin de journée (par exemple 10,7 % d'arrêts en retard en gare le mercredi à 18 h) ainsi que tard dans la nuit (entre 0 h et 2 h).
- **Lignes et gares les plus touchées** : les trains régionaux (notamment la ligne RA EXT avec près de 69 % d'arrêts en retard, suivie des lignes FART PE72 et RE73) et les liaisons transfrontalières (SNCF TGV, SBB TGV) affichent les taux de retard les plus élevés, tout comme les gares desservies par ces réseaux (en tête La Large-Journée à environ 64 %, suivie de Camedo et Le Boéchet).

*D'autres résultats et tendances spécifiques (par type de train, jour de la semaine ou indicateur de retard) peuvent être identifiés directement sur la page interactive en utilisant les filtres disponibles.*

## Définitions

- **Arrêt** : arrivée d'un train dans une gare, enregistrée avec son heure mesurée. Un train qui dessert 10 gares compte pour 10 arrêts.
- **Retard** : arrivée avec au moins 3 minutes de retard. Le seuil de 5 minutes est aussi calculé.
- **Jour d'exploitation** : une course après minuit compte pour la veille.
- Sont exclus : les courses supprimées, les passages sans arrêt et les arrivées sans heure mesurée.
- Les pourcentages se calculent par rapport au nombre d'arrêts.

## Limites

- Une arrivée « mesurée » est souvent la dernière prévision, et non une mesure exacte (voir la documentation d'opentransportdata.swiss).
- Les trajets sont tronqués aux frontières : les gares étrangères apparaissent partiellement.
- Les classements ignorent les lignes et gares de moins de 500 arrêts, car leurs pourcentages ne sont pas fiables.
- Les cases de la carte de chaleur comptant moins de 30 arrêts restent vides.
- Les écarts de date autour de minuit sont corrigés, et les retards hors de la plage -30 à +180 minutes sont écartés.

## Technologies

Python, pandas, NumPy, Plotly, Jupyter.

## Données

Source : Ist-Daten, opentransportdata.swiss, octobre 2026 (trains uniquement). Les fichiers de données ne sont pas inclus dans ce dépôt, en raison de leur taille.

## Reproduire l'analyse

1. Télécharge les fichiers `2026-10-JJ_istdaten.csv` d'octobre 2026 et place-les dans un dossier `Data/`.
2. Crée l'environnement virtuel : `python setup_env.py`
3. Active-le : `.venv\Scripts\activate` (Windows) ou `source .venv/bin/activate` (Linux, macOS)
4. Agrège les données : `python prepare_data.py`
5. Ouvre le notebook : `jupyter lab`, puis `retards_trains.ipynb`
6. Génère la page web : `python export_html.py` (résultat dans `docs/index.html`)

## Auteur

Pietro