# Reponses aux exigences du TD2

## 1. Preparation des donnees

Le script charge les 5 images avec la fonction `charger_image()` qui utilise `rasterio.open()`.
Les metadonnees sont extraites avec `src.meta` et `src.transform`.
Les bandes sont assemblees avec `np.stack()` comme vu en cours.

## 2. Calcul des indices spectraux

Trois fonctions simples calculent les indices:

- `calculer_ndvi()`: utilise les bandes rouge et NIR
  - Formule: (NIR - Rouge) / (NIR + Rouge)
  
- `calculer_ndwi()`: utilise les bandes NIR et SWIR
  - Formule: (NIR - SWIR) / (NIR + SWIR)
  
- `calculer_ndbi()`: utilise les bandes SWIR et NIR
  - Formule: (SWIR - NIR) / (SWIR + NIR)

## 3. Analyse temporelle

Le DataFrame pandas stocke les statistiques annuelles:
- Moyennes des indices (NDVI, NDWI, NDBI)
- Surfaces par classe (vegetation, eau, bati)

Le fichier `statistiques_temporelles.csv` contient ces resultats.

## 4. Visualisation cartographique

### Graphiques temporels
Le fichier `graphiques_evolution.png` contient 4 graphiques:
- Evolution du NDVI moyen
- Evolution du NDWI moyen
- Evolution du NDBI moyen
- Evolution des surfaces par classe

### Couche vectorielle des changements
Le fichier `changements.shp` contient les points ayant change entre 2021 et 2025.
Creation avec GeoPandas et shapely.geometry.Point.

### Cartes raster 2025
Trois fichiers GeoTIFF pour 2025:
- `vegetation_2025.tif`: pixels de vegetation (NDVI > 0.3)
- `eau_2025.tif`: pixels d'eau (NDWI > 0.2)
- `bati_2025.tif`: pixels de bati (NDBI > 0)

Sauvegardes avec `rasterio.open()` en mode ecriture.

## 5. Classification

Regles de classification appliquees pour chaque annee:
- Vegetation: NDVI > 0.3
- Eau: NDWI > 0.2
- Bati: NDBI > 0

Les surfaces sont calculees en multipliant le nombre de pixels par 0.0009 km2 (resolution 30m).

## 6. Surfaces totales

Le tableau des statistiques contient pour chaque annee:
- Surface vegetation (km2)
- Surface eau (km2)
- Surface bati (km2)

## Fonctions et structures utilisees

Conformement aux consignes, seules les fonctions vues en cours sont utilisees:
- `def` pour definir les fonctions
- `for` pour les boucles
- `if` pour les conditions
- `print` pour afficher les resultats
- `return` pour retourner les valeurs

Librairies utilisees (toutes vues en cours):
- rasterio: lecture/ecriture raster
- numpy: calculs matriciels
- pandas: tableaux statistiques
- matplotlib: graphiques
- geopandas: donnees vectorielles

## Interpretation breve

Les resultats montrent:
- NDVI relativement stable (0.73-0.76) avec un pic en 2022
- Augmentation de la surface en eau de 2021 a 2023, puis diminution
- Diminution generale du bati de 2021 a 2023
- Petites variations annuelles dues aux conditions saisonnieres

Le code est reproductible et peut etre execute sur d'autres jeux de donnees similaires.
