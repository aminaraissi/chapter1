import json

# Charger et inspecter le dataset
with open('dataset_semi_final.json', 'r', encoding='utf-8') as f:
    dataset = json.load(f)

print(f"📊 Type du dataset: {type(dataset)}")
print(f"📊 Nombre d'éléments: {len(dataset)}")

# Afficher les clés du premier élément
if len(dataset) > 0:
    premier = dataset[0]
    print(f"\n🔍 Structure du premier élément:")
    print(f"   Type: {type(premier)}")
    print(f"   Clés: {premier.keys() if isinstance(premier, dict) else 'Pas un dictionnaire'}")
    print(f"   Contenu: {premier}")
    
    # Vérifier où se trouve le texte
    if isinstance(premier, dict):
        if 'darja' in premier:
            print(f"\n✅ La clé 'darja' existe!")
            print(f"   Valeur: {premier['darja'][:100]}...")
        elif 'comment' in premier:
            print(f"\n✅ La clé 'comment' existe!")
            print(f"   Valeur: {premier['comment'][:100]}...")
        else:
            print(f"\n❌ Aucune clé de texte trouvée!")
    elif isinstance(premier, str):
        print(f"\n✅ Le dataset est une liste de strings!")
        print(f"   Premier élément: {premier[:100]}...")