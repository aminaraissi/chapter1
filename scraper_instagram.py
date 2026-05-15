import csv
import json

# === LIRE LE CSV DE FREE TURBO IG ===
fichier_csv = "instgramComments.csv"  # Le fichier que vous avez téléchargé

dataset = []

with open(fichier_csv, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Utiliser les bons noms de colonnes (en minuscules)
        commentaire = row.get('comment', '')
        if commentaire and len(commentaire) > 6:  # Garder les commentaires significatifs
            dataset.append({
                "darja": commentaire,
                "francais": "",
                "anglais": "",
                "metadata": {
                    "source": "instagram",
                    "username": row.get('user_name', ''),
                    "date": row.get('date', '')
                }
            })

# === SAUVEGARDER EN JSON ===
with open('dataset_instagram.json', 'w', encoding='utf-8') as f:
    json.dump(dataset, f, indent=2, ensure_ascii=False)

print(f"✅ {len(dataset)} commentaires convertis en JSON!")