import pandas as pd
import numpy as np

# Chargement des données
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/dataset_part_1.csv"
df = pd.read_csv(url)

# Affichage initial
print("✅ Données chargées :")
print(df.head(10))

# Pourcentage de valeurs manquantes par colonne
print("\n📉 Pourcentage de valeurs manquantes :")
print(df.isnull().sum() / len(df) * 100)

# Types de données
print("\n📊 Types de colonnes :")
print(df.dtypes)

# ============================
# 🔹 TASK 1 : Lancements par site
# ============================
print("\n🚀 Nombre de lancements par site :")
print(df['LaunchSite'].value_counts())

# ============================
# 🔹 TASK 2 : Orbits utilisés
# ============================
print("\n🛰️ Nombre de missions par type d'orbite :")
print(df['Orbit'].value_counts())

# ============================
# 🔹 TASK 3 : Résultats des missions
# ============================
landing_outcomes = df['Outcome'].value_counts()
print("\n📦 Occurrence des résultats d'atterrissage :")
print(landing_outcomes)

# Affichage indexé des types d’issue
print("\n🔢 Indexation des résultats :")
for i, outcome in enumerate(landing_outcomes.keys()):
    print(i, outcome)

# Mauvais résultats : atterrissages ratés ou non tentés
bad_outcomes = set(landing_outcomes.keys()[[1, 3, 5, 6, 7]])
print("\n❌ Résultats considérés comme échecs :", bad_outcomes)

# ============================
# 🔹 TASK 4 : Création de la variable 'Class'
# ============================

# 0 = échec, 1 = succès
landing_class = []
for outcome in df['Outcome']:
    if outcome in bad_outcomes:
        landing_class.append(0)
    else:
        landing_class.append(1)

df['Class'] = landing_class

# Vérification
print("\n🧪 Échantillon des classes :")
print(df[['Outcome', 'Class']].head(8))

# Taux de succès global
success_rate = df["Class"].mean()
print(f"\n✅ Taux de succès global : {round(success_rate * 100, 2)}%")

# ============================
# 💾 Export CSV
# ============================
df.to_csv("dataset_part_2.csv", index=False)
print("\n📁 Export terminé : fichier 'dataset_part_2.csv' sauvegardé.")

