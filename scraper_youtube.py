import googleapiclient.discovery
from youtube_transcript_api import YouTubeTranscriptApi
import csv
import json
import time

# === CONFIGURATION ===
API_KEY = "AIzaSyB1lsyxWupARmeyroA9zTowI0FoNKV2Yvg"  # Votre clé
VIDEO_IDS = [
    "tJIaYXCGSmU",
    "HlKa2Qg-_N0",
    "alZDGBJNbq0",
]

# Initialiser l'API
youtube = googleapiclient.discovery.build("youtube", "v3", developerKey=API_KEY)

# === 1. COLLECTER LES COMMENTAIRES (comme avant) ===
print("📝 Collecte des commentaires...")
with open('commentaires_complets.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['type', 'video_id', 'contenu', 'video_titre'])
    
    for video_id in VIDEO_IDS:
        print(f"  Vidéo: {video_id}")
        
        # Récupérer le titre de la vidéo
        try:
            video_request = youtube.videos().list(part="snippet", id=video_id)
            video_response = video_request.execute()
            titre = video_response['items'][0]['snippet']['title']
        except:
            titre = "Inconnu"
        
        # Récupérer les commentaires
        next_page_token = None
        while True:
            try:
                request = youtube.commentThreads().list(
                    part="snippet",
                    videoId=video_id,
                    maxResults=100,
                    pageToken=next_page_token
                )
                response = request.execute()
                
                for item in response['items']:
                    comment = item['snippet']['topLevelComment']['snippet']
                    writer.writerow(['commentaire', video_id, comment['textDisplay'], titre])
                
                next_page_token = response.get('nextPageToken')
                if not next_page_token:
                    break
                    
                time.sleep(0.5)
            except:
                break

# === 2. COLLECTER LES TRANSCRIPTIONS ===
print("\n🎤 Collecte des transcriptions...")
transcriptions = []

for video_id in VIDEO_IDS:
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        transcript = transcript_list.find_transcript(['fr', 'ar'])
        sous_titres = transcript.fetch()
        
        for element in sous_titres:
            transcriptions.append({
                'video_id': video_id,
                'texte': element['text'],
                'temps': element['start']
            })
        
        print(f"  ✅ {len(sous_titres)} phrases pour {video_id}")
    except:
        print(f"  ⚠️ Pas de transcription pour {video_id}")

# Sauvegarder les transcriptions
with open('transcriptions_completes.json', 'w', encoding='utf-8') as f:
    json.dump(transcriptions, f, indent=2, ensure_ascii=False)

print(f"\n🎉 SCRAPING COMPLET TERMINÉ!")
print(f"📊 Commentaires: dans commentaires_complets.csv")
print(f"📊 Transcriptions: {len(transcriptions)} phrases")