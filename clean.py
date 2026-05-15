import json
import re
import emoji
from collections import OrderedDict

# === CHARGER LE DATASET ===
with open('dataset_semi_final.json', 'r', encoding='utf-8') as f:
    dataset = json.load(f)

print(f"📊 Dataset original: {len(dataset)} commentaires")

# === INSPECTION DE LA STRUCTURE ===
if len(dataset) > 0:
    premier = dataset[0]
    print(f"\n🔍 Structure détectée:")
    if isinstance(premier, dict):
        print(f"   - Type: Liste de dictionnaires")
        print(f"   - Clés disponibles: {list(premier.keys())}")
        # Déterminer quelle clé contient le texte
        if 'darja' in premier:
            texte_key = 'darja'
        elif 'comment' in premier:
            texte_key = 'comment'
        elif 'text' in premier:
            texte_key = 'text'
        else:
            # Prendre la première clé qui contient du texte
            texte_key = None
            for k, v in premier.items():
                if isinstance(v, str) and len(v) > 10:
                    texte_key = k
                    break
            if not texte_key:
                texte_key = list(premier.keys())[0]  # Prendre la première clé par défaut
        print(f"   - Clé texte utilisée: '{texte_key}'")
    elif isinstance(premier, str):
        print(f"   - Type: Liste de strings")
        texte_key = None  # Pas de clé, c'est directement le texte
    else:
        print(f"   - Type inattendu: {type(premier)}")
        texte_key = None

# === FONCTIONS DE NETTOYAGE ===
def enlever_mentions(text):
    """Enlève les mentions @username"""
    return re.sub(r'@\w+', '', text)

def enlever_hashtags(text):
    """Enlève les hashtags #mot"""
    return re.sub(r'#\w+', '', text)

def enlever_emojis(text):
    """Enlève tous les émojis"""
    return emoji.replace_emoji(text, replace='')

def enlever_liens(text):
    """Enlève les liens URL"""
    text = re.sub(r'https?://\S+', '', text)
    text = re.sub(r'www\.\S+', '', text)
    return text

def enlever_numeros_telephone(text):
    """Enlève les suites de 8-12 chiffres (numéros de téléphone)"""
    return re.sub(r'\b\d{8,12}\b', '', text)

def enlever_chiffres_seuls(text):
    """Enlève les suites de 10 chiffres"""
    return re.sub(r'\b\d{10,}\b', '', text)

def enlever_caracteres_speciaux(text):
    """Enlève les caractères spéciaux mais garde les lettres arabes"""
    # Garder lettres arabes, lettres françaises, chiffres, espaces
    text = re.sub(r'[^\w\s\u0600-\u06FF]', ' ', text)
    return text

def enlever_anglais(text, mots_anglais):
    """Détecte et enlève les commentaires en anglais"""
    text_lower = text.lower()
    mots = text_lower.split()
    
    if len(mots) == 0:
        return False
    
    count_anglais = sum(1 for mot in mots if mot in mots_anglais)
    
    # Si plus de 30% des mots sont anglais, considérer comme anglais
    if count_anglais / len(mots) > 0.3:
        return True
    return False

def nettoyer_texte(text):
    """Applique tous les nettoyages de base"""
    if not isinstance(text, str):
        return ""
    
    original = text
    text = enlever_mentions(text)
    text = enlever_hashtags(text)
    text = enlever_emojis(text)
    text = enlever_liens(text)
    text = enlever_numeros_telephone(text)
    text = enlever_chiffres_seuls(text)
    text = enlever_caracteres_speciaux(text)
    
    # Nettoyer les espaces multiples
    text = re.sub(r'\s+', ' ', text)
    
    # Mettre en minuscule
    text = text.lower().strip()
    
    return text

# === LISTE DE MOTS ANGLAIS ===
mots_anglais = set([
    'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i',
    'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
    'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she',
    'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their',
    'what', 'so', 'up', 'out', 'if', 'about', 'who', 'get', 'which', 'go',
    'me', 'when', 'make', 'can', 'like', 'time', 'no', 'just', 'him', 'know',
    'take', 'people', 'into', 'year', 'your', 'good', 'some', 'could', 'them',
    'see', 'other', 'than', 'then', 'now', 'look', 'only', 'come', 'its', 'over',
    'think', 'also', 'back', 'after', 'use', 'two', 'how', 'our', 'work',
    'first', 'well', 'way', 'even', 'new', 'want', 'because', 'any', 'these',
    'give', 'day', 'most', 'us', 'please', 'english', 'french', 'arabic',
    'thank', 'thanks', 'welcome', 'hello', 'hi', 'yes', 'no', 'ok', 'okay',
    'love', 'beautiful', 'nice', 'good', 'great', 'amazing', 'perfect',
    'recipe', 'food', 'cooking', 'delicious', 'yummy', 'tasty'
])

# === TRAITEMENT ===
dataset_nettoye = []
seen_comments = set()
anglais_supprimes = 0
doublons_supprimes = 0
vides_supprimes = 0
erreurs = 0

for idx, item in enumerate(dataset):
    try:
        # Extraire le texte selon la structure
        if isinstance(item, dict):
            if texte_key and texte_key in item:
                texte_original = item[texte_key]
            else:
                # Chercher une clé qui contient du texte
                texte_original = ""
                for k, v in item.items():
                    if isinstance(v, str) and len(v) > 5:
                        texte_original = v
                        break
        elif isinstance(item, str):
            texte_original = item
        else:
            texte_original = ""
        
        # Nettoyer le texte
        texte_nettoye = nettoyer_texte(texte_original)
        
        # Ignorer si vide après nettoyage ou trop court
        if not texte_nettoye or len(texte_nettoye) < 3:
            vides_supprimes += 1
            continue
        
        # Vérifier si c'est de l'anglais
        if enlever_anglais(texte_nettoye, mots_anglais):
            anglais_supprimes += 1
            continue
        
        # Vérifier les doublons exacts
        if texte_nettoye in seen_comments:
            doublons_supprimes += 1
            continue
        
        seen_comments.add(texte_nettoye)
        
        # Créer l'item nettoyé
        if isinstance(item, dict):
            metadata = item.get('metadata', {}) if 'metadata' in item else {'source': 'instagram'}
        else:
            metadata = {'source': 'instagram', 'index': idx}
        
        item_nettoye = {
            "darja": texte_nettoye,
            "francais": "",
            "anglais": "",
            "metadata": metadata
        }
        dataset_nettoye.append(item_nettoye)
        
    except Exception as e:
        erreurs += 1
        print(f"⚠️ Erreur sur l'élément {idx}: {e}")
        continue

# === STATISTIQUES ===
print(f"\n📊 Statistiques de nettoyage:")
print(f"   - Commentaires originaux: {len(dataset)}")
print(f"   - Commentaires après nettoyage: {len(dataset_nettoye)}")
print(f"   - Commentaires supprimés (anglais): {anglais_supprimes}")
print(f"   - Commentaires supprimés (doublons): {doublons_supprimes}")
print(f"   - Commentaires supprimés (vides/courts): {vides_supprimes}")
print(f"   - Erreurs: {erreurs}")
print(f"   - Total supprimés: {anglais_supprimes + doublons_supprimes + vides_supprimes}")

# === APERÇU ===
if len(dataset_nettoye) > 0:
    print(f"\n📝 Aperçu des 10 premiers commentaires nettoyés:")
    for i, item in enumerate(dataset_nettoye[:10]):
        print(f"{i+1}. {item['darja'][:100]}...")
else:
    print(f"\n❌ Aucun commentaire nettoyé!")
    print(f"   Vérifie le format de ton fichier JSON avec le script de diagnostic.")

# === SAUVEGARDER ===
with open('dataset_instagram_nettoye.json', 'w', encoding='utf-8') as f:
    json.dump(dataset_nettoye, f, indent=2, ensure_ascii=False)

print(f"\n✅ Dataset nettoyé sauvegardé dans 'dataset_instagram_nettoye.json'")