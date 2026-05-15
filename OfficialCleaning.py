import json
import re
import emoji
import subprocess
import sys
import os

# Install emoji package if not available
try:
    import emoji
except ImportError:
    print("Installing emoji package...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "emoji"])
    import emoji

def clean_darija_text(text):
    if not isinstance(text, str):
        return ""
    
    # Remove emojis
    text = emoji.replace_emoji(text, '')
    
    # Remove mentions (@username)
    text = re.sub(r'@\w+', '', text)
    
    # Remove hashtags but keep the word (remove # symbol)
    text = re.sub(r'#', '', text)
    
    # Remove timestamps (like 00:00, 1:23, etc.)
    text = re.sub(r'\b\d{1,2}[:.]\d{2}\b', '', text)
    
    # Remove links (http, https, www, etc.)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Remove numbers and number sequences (including lone digits)
    text = re.sub(r'\b\d+\b', '', text)
    
    # French words to remove
    french_words = [
        'bonjour', 'merci', 'oui', 'non', 'salut', 'tres', 'bien', 'tres bien',
        'voila', 'pour', 'dans', 'avec', 'cest', 'c\'est', 'cette', 'ces', 'mes',
        'tes', 'ses', 'nos', 'vos', 'leur', 'leurs', 'mon', 'ton', 'son', 'ma',
        'ta', 'sa', 'mes', 'tes', 'ses', 'notre', 'votre', 'leur', 'leurs', 'ce',
        'cet', 'cette', 'ces', 'il', 'elle', 'ils', 'elles', 'nous', 'vous', 'je',
        'tu', 'il', 'elle', 'on', 'nous', 'vous', 'ils', 'elles', 'le', 'la', 'les',
        'lui', 'leur', 'eux', 'y', 'en', 'un', 'une', 'des', 'du', 'de', 'la', 'les',
        'au', 'aux', 'a', 'apres', 'avant', 'avec', 'chez', 'contre', 'dans', 'de',
        'depuis', 'derriere', 'devant', 'durant', 'en', 'entre', 'envers', 'environ',
        'jusque', 'malgre', 'par', 'parmi', 'pendant', 'pour', 'pres', 'sans', 'sous',
        'sur', 'vers', 'via', 'etre', 'avoir', 'faire', 'aller', 'venir', 'voir',
        'savoir', 'pouvoir', 'vouloir', 'devoir', 'falloir', 'pleuvoir', 'neiger',
        'manger', 'boire', 'dormir', 'parler', 'aimer', 'appeler', 'chercher',
        'trouver', 'donner', 'prendre', 'mettre', 'dire', 'ecrire', 'lire', 'entendre',
        'comprendre', 'apprendre', 'attendre', 'repondre', 'demander', 'payer',
        'commencer', 'finir', 'partir', 'arriver', 'rester', 'passer', 'tourner',
        'retourner', 'entrer', 'sortir', 'monter', 'descendre', 'tomber', 'lever',
        'baisser', 'ouvrir', 'fermer', 'montrer', 'regarder', 'voir', 'sembler',
        'paraitre', 'devenir', 'rester', 'demeurer', 'habiter', 'vivre', 'mourir',
        'naitre', 'grandir', 'vieillir', 'changer', 'continuer', 'arreter', 'quitter',
        'laisser', 'garder', 'tenir', 'porter', 'sentir', 'ressentir', 'penser',
        'croire', 'imaginer', 'rever', 'desirer', 'souhaiter', 'esperer', 'crier',
        'pleurer', 'rire', 'sourire', 'chanter', 'danser', 'jouer', 'travailler',
        'etudier', 'enseigner', 'apprendre', 'comprendre', 'savoir', 'connaitre',
        'reconnaitre', 'oublier', 'rappeler', 'expliquer', 'raconter', 'decrire',
        'discuter', 'parler', 'ecouter', 'entendre', 'voir', 'regarder', 'observer',
        'remarquer', 'constater', 'noter', 'ecrire', 'lire', 'compter', 'calculer',
        'mesurer', 'peser', 'tester', 'essayer', 'tenter', 'oser', 'pouvoir',
        'vouloir', 'devoir', 'falloir', 'necessaire', 'important', 'possible',
        'impossible', 'probable', 'certain', 'sure', 'vrai', 'faux', 'bon', 'mauvais',
        'beau', 'joli', 'laid', 'grand', 'petit', 'long', 'court', 'large', 'etroit',
        'haut', 'bas', 'profond', 'superficiel', 'lourd', 'leger', 'chaud', 'froid',
        'doux', 'dur', 'mou', 'sec', 'humide', 'propre', 'sale', 'neuf', 'vieux',
        'jeune', 'nouveau', 'ancien', 'moderne', 'contemporain', 'actuel', 'futur',
        'passe', 'present', 'hier', 'aujourdhui', 'demain', 'maintenant', 'apres',
        'avant', 'toujours', 'jamais', 'parfois', 'souvent', 'rarement', 'tard',
        'tot', 'deja', 'encore', 'toujours', 'bientot', 'desormais', 'des lors',
        'depuis', 'jusqua', 'vers', 'environ', 'presque', 'exactement', 'precisement',
        'environ', 'a peu pres', 'plus', 'moins', 'autant', 'tant', 'tellement',
        'trop', 'assez', 'suffisamment', 'beaucoup', 'peu', 'un peu', 'tres',
        'extremement', 'vraiment', 'reellement', 'effectivement', 'finalement',
        'enfin', 'alors', 'donc', 'puis', 'ensuite', 'ainsi', 'comme', 'comment',
        'pourquoi', 'quand', 'ou', 'do', 'd\'ou', 'par ou', 'vers ou', 'jusqu\'ou',
        'algerie', 'france', 'paris', 'maroc', 'tunisie', 'algeria', 'morocco'
    ]
    
    # English words to remove
    english_words = [
        'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i', 'it', 'for',
        'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at', 'this', 'but', 'his',
        'by', 'from', 'they', 'we', 'say', 'her', 'she', 'or', 'an', 'will', 'my',
        'one', 'all', 'would', 'there', 'their', 'what', 'so', 'up', 'out', 'if',
        'about', 'who', 'get', 'which', 'go', 'me', 'when', 'make', 'can', 'like',
        'time', 'no', 'just', 'him', 'know', 'take', 'people', 'into', 'year',
        'your', 'good', 'some', 'could', 'them', 'see', 'other', 'than', 'then',
        'now', 'look', 'only', 'come', 'its', 'over', 'think', 'also', 'back',
        'after', 'use', 'two', 'how', 'our', 'work', 'first', 'well', 'way',
        'even', 'new', 'want', 'because', 'any', 'these', 'give', 'day', 'most',
        'us', 'is', 'was', 'are', 'been', 'has', 'had', 'were', 'said', 'did',
        'get', 'may', 'am', 'very', 'too', 'here', 'there', 'where', 'why', 'who',
        'which', 'when', 'what', 'how', 'again', 'further', 'once', 'always',
        'never', 'sometimes', 'often', 'usually', 'maybe', 'perhaps', 'please',
        'yes', 'no', 'thanks', 'thank', 'hello', 'hi', 'hey', 'goodbye', 'bye',
        'sorry', 'excuse', 'welcome', 'dear', 'love', 'like', 'hate', 'hope',
        'wish', 'need', 'must', 'should', 'could', 'would', 'might', 'may',
        'shall', 'will', 'can', 'able', 'unable', 'possible', 'impossible',
        'likely', 'unlikely', 'certain', 'sure', 'unsure', 'maybe', 'perhaps',
        'probably', 'possibly', 'definitely', 'absolutely', 'completely',
        'totally', 'entirely', 'fully', 'partly', 'mostly', 'mainly', 'largely',
        'greatly', 'highly', 'deeply', 'strongly', 'weakly', 'barely', 'hardly',
        'scarcely', 'almost', 'nearly', 'approximately', 'roughly', 'exactly',
        'precisely', 'just', 'right', 'wrong', 'true', 'false', 'real', 'fake',
        'actual', 'current', 'previous', 'next', 'last', 'first', 'second',
        'third', 'fourth', 'fifth', 'single', 'double', 'triple', 'multiple',
        'few', 'several', 'many', 'much', 'more', 'most', 'less', 'least',
        'little', 'lot', 'lots', 'plenty', 'enough', 'sufficient', 'insufficient',
        'good', 'better', 'best', 'bad', 'worse', 'worst', 'new', 'old',
        'young', 'big', 'small', 'large', 'tiny', 'huge', 'great', 'little',
        'algeria', 'algerian', 'france', 'french', 'morocco', 'moroccan'
    ]
    
    # Function to remove French/English words (case insensitive)
    def remove_foreign_words(text, word_list):
        words = text.split()
        cleaned_words = []
        for word in words:
            # Remove punctuation from the word for comparison
            clean_word = re.sub(r'[^\w\s]', '', word).lower()
            if clean_word and clean_word not in word_list:
                cleaned_words.append(word)
        return ' '.join(cleaned_words)
    
    text = remove_foreign_words(text, french_words)
    text = remove_foreign_words(text, english_words)
    
    # Remove standalone French/English characters/symbols
    text = re.sub(r'\b[a-zA-Z]\b', '', text)
    
    # Keep only Arabic characters, spaces, and basic punctuation
    arabic_pattern = re.compile(r'[^\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\u0660-\u0669\u06F0-\u06F9\s\.\,\!\?\:\;\-]')
    text = arabic_pattern.sub('', text)
    
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    # Strip leading/trailing spaces and punctuation
    text = text.strip(' .,;:!?-')
    
    return text

def process_json_file(input_file, output_file):
    try:
        # Check if input file exists
        if not os.path.exists(input_file):
            print(f"\n❌ ERROR: File '{input_file}' not found in current folder!")
            print(f"Current folder: {os.getcwd()}")
            print("\nPlease make sure:")
            print(f"1. '{input_file}' is in this folder")
            print("2. The file name is exactly 'a.json' (case sensitive)")
            return False
        
        # Read the JSON file
        print(f"📂 Reading file: {input_file}")
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"✅ Found {len(data)} comments to process")
        
        # Process each item
        cleaned_data = []
        empty_count = 0
        
        for i, item in enumerate(data, 1):
            if isinstance(item, dict) and 'darja' in item:
                original = item['darja']
                cleaned = clean_darija_text(original)
                
                # Only add if there's text left after cleaning
                if cleaned and cleaned.strip():
                    cleaned_data.append({"darja": cleaned})
                else:
                    empty_count += 1
        
        # Write the cleaned data to a new JSON file
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(cleaned_data, f, ensure_ascii=False, indent=2)
        
        print("\n" + "="*50)
        print("✅ CLEANING COMPLETE!")
        print("="*50)
        print(f"📊 Original comments: {len(data)}")
        print(f"✨ Cleaned comments: {len(cleaned_data)}")
        print(f"🗑️ Empty comments removed: {empty_count}")
        if len(data) > 0:
            print(f"📈 Success rate: {(len(cleaned_data)/len(data))*100:.1f}%")
        print(f"\n💾 Output saved to: {output_file}")
        print(f"📍 Location: {os.path.abspath(output_file)}")
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"\n❌ ERROR: Invalid JSON format in {input_file}")
        print(f"Details: {e}")
        return False
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        import traceback
        traceback.print_exc()
        return False

# ============================================
# MAIN PROGRAM - OPTION 1 (Files in same folder)
# ============================================

print("\n" + "="*60)
print("🗣️  DARIJA COMMENT CLEANER - OPTION 1")
print("="*60)
print("\n📁 Current folder:", os.getcwd())
print("📋 Looking for: a.json")
print("-"*60)

# Set file names (both in same folder)
input_filename = "dataset_semi_final.json"
output_filename = "nrmlmo_cleaned.json"

# Ask for confirmation
print(f"\nInput file:  {input_filename}")
print(f"Output file: {output_filename}")
print("-"*60)

confirm = input("\nStart cleaning? (y/n): ").strip().lower()

if confirm == 'y' or confirm == 'yes':
    print("\n" + "-"*60)
    print("🔄 Starting cleaning process...")
    print("-"*60)
    
    success = process_json_file(input_filename, output_filename)
    
    if success:
        print("\n" + "="*60)
        print("🎉 ALL DONE! Your cleaned file is ready.")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("❌ Cleaning failed. Please check the errors above.")
        print("="*60)
else:
    print("\n❌ Operation cancelled.")

print("\nPress Enter to exit...")
input()