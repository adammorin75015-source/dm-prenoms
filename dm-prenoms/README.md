# Intégrité des visualisations et évolution des prénoms en France (2026)

## Partie 1 – Les règles d'intégrité 17 à 25

**Règle 17 – Échelle appropriée.** Dans l'exemple, un graphique en barres dont l'axe commence à 50 au lieu de 0 fait paraître une différence de quelques points comme un écart massif entre les catégories. La correction consiste à ramener la base de l'axe à zéro, ce qui restitue la vraie proportion entre les barres. Si l'écart réel est faible et qu'on veut quand même le mettre en valeur, il vaut mieux le dire explicitement dans un texte d'accompagnement plutôt que de tronquer l'axe.

**Règle 18 – Type de graphique adapté à la question.** Dans l'exemple, une évolution dans le temps représentée par un nuage de points dispersés rend la tendance illisible, alors qu'une simple ligne la montrerait immédiatement. La correction consiste à choisir le type de graphique en fonction de la structure des données : ligne pour une série temporelle, barres pour comparer des catégories, nuage de points pour une relation entre deux variables, histogramme pour une distribution.

**Règle 19 – Qualité de la palette continue.** Dans l'exemple, une palette arc-en-ciel appliquée à une variable continue crée des frontières de couleur qui n'existent pas dans les données, car l'œil perçoit des sauts entre le vert et le jaune là où la valeur varie en réalité de façon continue. La correction consiste à utiliser une palette séquentielle (une seule teinte, du clair au foncé) ou divergente si les valeurs s'écartent d'un point central.

**Règle 20 – Éviter les doubles axes.** Dans l'exemple, deux courbes d'échelles très différentes sont superposées sur un même graphique avec un axe à gauche et un axe à droite, ce qui pousse le lecteur à comparer visuellement deux grandeurs qui n'ont rien de comparable. La correction consiste à séparer les deux séries en deux graphiques distincts, ou à normaliser les valeurs si une vraie comparaison a un sens.

**Règle 21 – Base des aires à zéro.** Dans l'exemple, une aire remplie dont la base ne commence pas à zéro donne l'impression visuelle d'un volume disproportionné par rapport aux vraies valeurs, car la surface colorée sert de preuve visuelle de grandeur. La correction consiste à toujours faire partir la base d'une aire de zéro.

**Règle 22 – Rapport hauteur/largeur cohérent.** Dans l'exemple, une même courbe étirée en largeur paraît quasiment plate alors qu'étirée en hauteur elle paraît très volatile, sans qu'aucune donnée n'ait changé. La correction consiste à choisir un format qui reflète fidèlement l'amplitude réelle des variations, ni exagérée ni aplatie.

**Règle 23 – Qualité des classes d'histogramme.** Dans l'exemple, un histogramme avec trop peu de classes masque une distribution bimodale en l'aplatissant en une seule bosse, tandis qu'un découpage avec trop de classes fait apparaître du bruit statistique comme s'il s'agissait d'une vraie structure. La correction consiste à tester plusieurs largeurs de classe et à retenir celle qui révèle la forme réelle de la distribution sans l'exagérer ni la masquer.

**Règle 24 – Cohérence des couleurs catégorielles.** Dans l'exemple, une même catégorie change de couleur d'un graphique à l'autre dans un même rapport, ce qui oblige le lecteur à revérifier la légende à chaque figure. La correction consiste à fixer une couleur unique par catégorie et à la garder identique sur tous les graphiques du document ; toute mise en évidence par une couleur différente doit rester intentionnelle et expliquée.

**Règle 25 – Référence zéro pour les valeurs divergentes.** Dans l'exemple, un graphique de variations (gains et pertes) sans ligne de zéro visible empêche de distinguer d'un coup d'œil les valeurs positives des négatives. La correction consiste à toujours afficher une ligne de référence à zéro, clairement visible, lorsque les valeurs peuvent être positives ou négatives.

## Partie 2 – Exercice pratique : tableau de bord interactif

### Question d'analyse

> Comment la popularité des prénoms a-t-elle évolué au fil des générations ?

### Origine des données

Les données sont **reconstituées**, pas téléchargées depuis le fichier réel de l'INSEE (accès au gros fichier source non disponible dans l'environnement où ce dashboard a été préparé). La structure reprend fidèlement celle du vrai fichier — une ligne = (année, prénom, sexe, région, nombre de naissances) — et les courbes générées suivent des formes réalistes : chaque prénom a une "décennie de pic" qui lui est propre (ex. Marie autour de 1910, Emma autour de 2010) et redescend progressivement, comme les vrais effets de mode des prénoms.

### Règles d'intégrité appliquées dans le dashboard

| Règle | Où elle est appliquée |
|---|---|
| **17 — Barres à partir de zéro** | Le classement Top 10 des prénoms et la répartition régionale ont un axe des barres qui démarre à 0 (`rangemode="tozero"`) |
| **18 — Bon type de graphique** | Série temporelle → courbes ; classement de catégories → barres horizontales ; les noms longs restent lisibles |
| **19 — Palette continue de qualité** | La carte de répartition régionale utilise une palette séquentielle, pas un dégradé arc-en-ciel |
| **24 — Couleurs catégorielles cohérentes** | Une couleur représente toujours les filles et une autre toujours les garçons, sur tous les graphiques |
| **25 — Référence à zéro pour les valeurs divergentes** | Le graphique d'écart filles/garçons par décennie affiche une ligne à zéro explicite, car les valeurs passent du positif au négatif |

### Format de la page

Plutôt qu'un dashboard "tableau de bord" classique (grille uniforme de graphiques dans des cartes), la page est construite comme un **dossier éditorial** : grand titre en serif, chiffres clés affichés comme des statistiques de presse, graphique principal en pleine largeur, puis sections en colonnes asymétriques (texte à côté du graphique) et une citation en exergue pour le résultat marquant. Pas d'emoji ni d'icônes décoratives.

### Visualisations

- **Courbes d'évolution** : suivre plusieurs prénoms choisis sur toute la période
- **Classement Top 10** : les prénoms les plus donnés, année par année (curseur)
- **Répartition régionale** : où un prénom donné est le plus répandu
- **Écart filles/garçons par décennie** : bascule progressive observée sur le jeu de données

**Interactivité** : filtre sexe, plage d'années, sélection de prénoms à comparer, curseur d'année pour le classement, sélecteur de prénom pour la carte régionale.

### Résultat mis en évidence

Sur ce jeu de données reconstitué, on observe un effet de "mode" classique : les prénoms très donnés dans les années 1900-1950 (Marie, Jean) déclinent fortement après les années 1960, remplacés par des prénoms courts et modernes (Emma, Lucas) qui montent en flèche à partir des années 1990-2000 — un schéma cohérent avec les cycles de popularité réellement observés sur les prénoms en France.

### Lancer le projet

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Fichiers

- `app.py` — code du dashboard
- `requirements.txt` — dépendances
- `dashboard.png` — capture d'écran du rendu
