import pandas as pd
import sqlite3

# === 1. Téléchargement du CSV SpaceX
csv_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
df = pd.read_csv(csv_url)

print("✅ Données SpaceX chargées")
print(df.head(3))

# === 2. Création base SQLite et insertion
conn = sqlite3.connect("spacex.db")
df.to_sql("SPACEX_MISSIONS", conn, if_exists="replace", index=False)

print("✅ Table SQL 'SPACEX_MISSIONS' créée")

# === 3. Requête SQL — Task 10
query = """
SELECT 
    Mission_Outcome, 
    COUNT(*) AS Outcome_Count
FROM 
    SPACEX_MISSIONS
WHERE 
    Date BETWEEN '2010-06-04' AND '2017-03-20'
GROUP BY 
    Mission_Outcome
ORDER BY 
    Outcome_Count DESC;
"""

print("\n🔍 Résultat — Task 10 :")
result = pd.read_sql_query(query, conn)
print(result)

# === 4. Export facultatif
result.to_csv("task10_outcome_ranking.csv", index=False)
print("\n📁 Résultat sauvegardé dans 'task10_outcome_ranking.csv'")

