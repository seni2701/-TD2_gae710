import rasterio
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point

# Fonction pour charger une image
def charger_image(chemin):
    with rasterio.open(chemin) as src:
        bandes = []
        for i in range(1, src.count + 1):
            bande = src.read(i)
            bandes.append(bande)
        return np.stack(bandes, axis=0), src.meta, src.transform

# Fonction pour calculer NDVI
def calculer_ndvi(rouge, nir):
    ndvi = (nir - rouge) / (nir + rouge + 0.0001)
    return ndvi

# Fonction pour calculer NDWI
def calculer_ndwi(nir, swir):
    ndwi = (nir - swir) / (nir + swir + 0.0001)
    return ndwi

# Fonction pour calculer NDBI
def calculer_ndbi(swir, nir):
    ndbi = (swir - nir) / (swir + nir + 0.0001)
    return ndbi

# Fonctions de sauvegarde
def sauvegarder_statistiques(df, chemin):
    df.to_csv(chemin, index=False)
    print(f"Statistiques sauvegardees dans {chemin}")

def sauvegarder_graphiques(fig, chemin):
    fig.savefig(chemin, dpi=300)
    print(f"Graphiques sauvegardes dans {chemin}")

def sauvegarder_shapefile(gdf, chemin):
    gdf.to_file(chemin)
    print(f"Shapefile sauvegarde dans {chemin}")

def sauvegarder_cartes_2025(classes, chemin_base):
    meta_2025 = classes[2025]['meta'].copy()
    meta_2025.update(count=1, dtype='uint8')
    
    with rasterio.open(f'{chemin_base}/vegetation_2025.tif', 'w', **meta_2025) as dst:
        dst.write(classes[2025]['vegetation'].astype('uint8'), 1)
    
    with rasterio.open(f'{chemin_base}/eau_2025.tif', 'w', **meta_2025) as dst:
        dst.write(classes[2025]['eau'].astype('uint8'), 1)
    
    with rasterio.open(f'{chemin_base}/bati_2025.tif', 'w', **meta_2025) as dst:
        dst.write(classes[2025]['bati'].astype('uint8'), 1)
    
    print(f"Cartes 2025 sauvegardees dans {chemin_base}")

# Liste des chemins des images
filename = [
    r'/home/snabraham6/#TD2_GMQ710_aut25/Landsat89_Sherbrooke_RGBNIRSWI_2021.tif',
    r'/home/snabraham6/#TD2_GMQ710_aut25/Landsat89_Sherbrooke_RGBNIRSWI_2022.tif',
    r'/home/snabraham6/#TD2_GMQ710_aut25/Landsat89_Sherbrooke_RGBNIRSWI_2023.tif',
    r'/home/snabraham6/#TD2_GMQ710_aut25/Landsat89_Sherbrooke_RGBNIRSWI_2024.tif',
    r'/home/snabraham6/#TD2_GMQ710_aut25/Landsat89_Sherbrooke_RGBNIRSWI_2025.tif'
]

annees = [2021, 2022, 2023, 2024, 2025]

# Dictionnaires pour stocker les resultats
resultats_ndvi = {}
resultats_ndwi = {}
resultats_ndbi = {}
classes = {}

print("Debut de l'analyse...")

# Boucle sur chaque image
for i in range(len(filename)):
    annee = annees[i]
    print(f"Traitement de l'annee {annee}")
    
    # Charger l'image
    image, meta, transform = charger_image(filename[i])
    
    # Extraire les bandes
    rouge = image[0].astype(float)
    vert = image[1].astype(float)
    bleu = image[2].astype(float)
    nir = image[3].astype(float)
    swir = image[4].astype(float)
    
    # Calculer les indices
    ndvi = calculer_ndvi(rouge, nir)
    ndwi = calculer_ndwi(nir, swir)
    ndbi = calculer_ndbi(swir, nir)
    
    # Stocker les indices
    resultats_ndvi[annee] = ndvi
    resultats_ndwi[annee] = ndwi
    resultats_ndbi[annee] = ndbi
    
    # Classification simple
    vegetation = (ndvi > 0.3)
    eau = (ndwi > 0.2)
    bati = (ndbi > 0)
    
    classes[annee] = {
        'vegetation': vegetation,
        'eau': eau,
        'bati': bati,
        'meta': meta,
        'transform': transform
    }

# Calcul des statistiques
stats_data = []
for annee in annees:
    ndvi = resultats_ndvi[annee]
    ndwi = resultats_ndwi[annee]
    ndbi = resultats_ndbi[annee]
    
    stats_data.append({
        'Annee': annee,
        'NDVI_moyen': np.nanmean(ndvi),
        'NDWI_moyen': np.nanmean(ndwi),
        'NDBI_moyen': np.nanmean(ndbi),
        'Surface_vegetation_km²': np.sum(classes[annee]['vegetation']) * 0.0009,
        'Surface_eau_km²': np.sum(classes[annee]['eau']) * 0.0009,
        'Surface_bati_km²': np.sum(classes[annee]['bati']) * 0.0009
    })

# Creation du DataFrame
df_stats = pd.DataFrame(stats_data)
print("\nStatistiques temporelles:")
print(df_stats)

# Creation des graphiques
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

axes[0, 0].plot(df_stats['Annee'], df_stats['NDVI_moyen'], marker='o')
axes[0, 0].set_title('Evolution du NDVI')
axes[0, 0].set_xlabel('Annee')
axes[0, 0].set_ylabel('NDVI moyen')

axes[0, 1].plot(df_stats['Annee'], df_stats['NDWI_moyen'], marker='o', color='blue')
axes[0, 1].set_title('Evolution du NDWI')
axes[0, 1].set_xlabel('Annee')
axes[0, 1].set_ylabel('NDWI moyen')

axes[1, 0].plot(df_stats['Annee'], df_stats['NDBI_moyen'], marker='o', color='red')
axes[1, 0].set_title('Evolution du NDBI')
axes[1, 0].set_xlabel('Annee')
axes[1, 0].set_ylabel('NDBI moyen')

axes[1, 1].plot(df_stats['Annee'], df_stats['Surface_vegetation_km²'], marker='o', label='Vegetation')
axes[1, 1].plot(df_stats['Annee'], df_stats['Surface_eau_km²'], marker='o', label='Eau')
axes[1, 1].plot(df_stats['Annee'], df_stats['Surface_bati_km²'], marker='o', label='Bati')
axes[1, 1].set_title('Evolution des surfaces')
axes[1, 1].set_xlabel('Annee')
axes[1, 1].set_ylabel('Surface (km²)')
axes[1, 1].legend()

plt.tight_layout()

# Detection des changements
print("\nDetection des changements...")
points_changements = []

veg_2021 = classes[2021]['vegetation']
veg_2025 = classes[2025]['vegetation']
changement = veg_2021 != veg_2025

hauteur, largeur = changement.shape
transform = classes[2025]['transform']

for y in range(0, hauteur, 50):
    for x in range(0, largeur, 50):
        if changement[y, x]:
            lon, lat = transform * (x, y)
            points_changements.append({
                'geometry': Point(lon, lat),
                'annee_changement': 2025,
                'type': 'vegetation'
            })

print(f"Nombre de points de changement detectes: {len(points_changements)}")

if len(points_changements) > 0:
    gdf_changements = gpd.GeoDataFrame(points_changements, crs=classes[2025]['meta']['crs'])
else:
    gdf_changements = None

print("\n" + "="*70)
print("Resultats disponibles en memoire")
print("="*70)
print("\nPour sauvegarder les resultats, utilise les fonctions suivantes:")
print("\n1. sauvegarder_statistiques(r'/home/snabraham6/#TD2_GMQ710_aut25/df_stats')")
print("2. sauvegarder_graphiques(r'/home/snabraham6/#TD2_GMQ710_aut25/fig.png')")
print("3. sauvegarder_shapefile(r'/home/snabraham6/#TD2_GMQ710_aut25/gdf_changements.shp')")
print("4. sauvegarder_cartes_2025(r'/home/snabraham6/#TD2_GMQ710_aut25/classes')")

plt.show()
