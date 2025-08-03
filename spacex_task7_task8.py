import pandas as pd

# === 1. Chargement des données nettoyées précédentes ===
df = pd.read_csv("dataset_part_2.csv")

# === 2. Création du sous-ensemble de colonnes utiles ===
# On retire les colonnes non pertinentes pour l'entraînement
features = df[['Orbit', 'LaunchSite', 'LandingPad', 'Serial',
               'PayloadMass', 'Flights', 'GridFins', 'Reused', 'Legs', 'Block', 'ReusedCount']]

# === 3. One-hot encoding des colonnes catégorielles ===
features_one_hot = pd.get_dummies(features, columns=['Orbit', 'LaunchSite', 'LandingPad', 'Serial'])

# === 4. Conversion de toutes les colonnes en float64 ===
features_one_hot = features_one_hot.astype('float64')

# === 5. Affichage des premières lignes ===
print("✅ Aperçu des données encodées :")
print(features_one_hot.head())

# === 6. Export vers CSV ===
features_one_hot.to_csv('dataset_part_3.csv', index=False)
print("\n📁 Export terminé : 'dataset_part_3.csv'")

