# TD2 - Analyse Temporelle d'Images Satellites

## Description
Ce projet analyse l'evolution de la couverture vegetale et de l'occupation du sol sur Sherbrooke entre 2021 et 2025 a partir d'images satellites Landsat-8 et Landsat-9.

## Donnees utilisees
- 5 images multispectrales (Landsat 8/9)
- Periode: 2021 a 2025
- Zone: Sherbrooke, Quebec
- Bandes: Rouge, Vert, Bleu, Proche Infrarouge (NIR), SWIR

## Bibliotheques necessaires
```
pip install rasterio
pip install numpy
pip install pandas
pip install matplotlib
pip install geopandas
```

## Structure du code

### Fonctions principales
- `charger_image()`: charge une image GeoTIFF
- `calculer_ndvi()`: calcule l'indice de vegetation
- `calculer_ndwi()`: calcule l'indice d'humidite
- `calculer_ndbi()`: calcule l'indice de bati

### Indices calcules
- **NDVI** (Normalized Difference Vegetation Index): mesure la vegetation
- **NDWI** (Normalized Difference Water Index): detecte l'eau
- **NDBI** (Normalized Difference Built-up Index): identifie les zones baties

### Regles de classification
- Vegetation: NDVI > 0.3
- Eau: NDWI > 0.2
- Bati: NDBI > 0

## Execution du code
```
python analyse_temporelle.py
```

## Fichiers generes

### 1. Statistiques
- `statistiques_temporelles.csv`: tableau des moyennes annuelles

### 2. Graphiques
- `graphiques_evolution.png`: evolution des indices et surfaces

### 3. Couches vectorielles
- `changements.shp`: points ayant change entre 2021 et 2025

### 4. Cartes raster 2025
- `vegetation_2025.tif`: carte de la vegetation
- `eau_2025.tif`: carte de l'eau
- `bati_2025.tif`: carte du bati

## Interpretation des resultats

### Tendances observees
Le script calcule automatiquement:
- L'evolution moyenne des indices spectraux
- Les surfaces occupees par chaque classe (vegetation, eau, bati)
- Les zones de changement entre 2021 et 2025

Les graphiques permettent de visualiser:
- La tendance generale de la vegetation (NDVI)
- L'evolution de l'humidite et de l'eau (NDWI)
- L'expansion ou la reduction du bati (NDBI)

### Limites
- La classification est simplifiee (seuils fixes)
- L'echantillonnage des changements est reduit (tous les 50 pixels)
- Les nuages et ombres ne sont pas filtres

## Auteurs

Ibrahima Sene et Nourredine Anaroua FODI
GMQ710 - Travail Dirige 2
Date: Novembre 2025
