import yt_dlp
import sys
import os
import random
import time

# --- Couleurs et UI ---
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'


def print_banner():
    print(f"{Colors.HEADER}{Colors.BOLD}=================================================={Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}           YOUTUBE DOWNLOADER (yt-dlp)            {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}=================================================={Colors.ENDC}")
    print()

def get_user_choice(prompt, options, default=None):
    print(f"{Colors.CYAN}{Colors.BOLD}{prompt}{Colors.ENDC}")
    for key, value in options.items():
        if key == default:
            print(f"  ({key}) {value} {Colors.GREEN}[Défaut]{Colors.ENDC}")
        else:
            print(f"  ({key}) {value}")
    
    while True:
        user_input = input(f"\n{Colors.GREEN}Votre choix (Entrée pour {default}) > {Colors.ENDC}").strip().lower()
        
        if not user_input and default:
            return default
            
        if user_input in options:
            return user_input
        print(f"{Colors.FAIL}[!] Choix invalide. Veuillez choisir parmi {', '.join(options.keys())}.{Colors.ENDC}")

def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', 'N/A').strip()
        eta = d.get('eta', 'N/A')
        speed = d.get('_speed_str', 'N/A')
        print(f"{Colors.BLUE}[*] Téléchargement : {percent} | Vitesse : {speed} | Restant : {eta}s{Colors.ENDC}", end='\r')
    elif d['status'] == 'finished':
        print(f"\n{Colors.GREEN}[+] Téléchargement terminé. Traitement en cours...{Colors.ENDC}")

# --- Programme Principal ---

print_banner()

# 1. URL
if len(sys.argv) > 1:
    video_url = sys.argv[1]
    print(f"{Colors.CYAN}URL détectée : {Colors.ENDC}{video_url}")
else:
    video_url = input(f"{Colors.CYAN}Veuillez coller l'URL de la vidéo YouTube : {Colors.ENDC}").strip()

print()

# 2. Format (Audio vs Vidéo)
format_options = {
    '1': 'Audio (MP3)',
    '2': 'Vidéo (MP4)'
}
# Default: 2 (Vidéo)
format_choice = get_user_choice("Quel format souhaitez-vous ?", format_options, default='2')
print()

# 3. Qualité
# Default: Moyenne
if format_choice == '1': # Audio
    audio_quality_options = {
        '1': 'Meilleure possible (Best)',
        '2': 'Haute (192 kbps)',
        '3': 'Moyenne (128 kbps)'
    }
    # Default: 3 (Moyenne)
    q_choice = get_user_choice("Quelle qualité audio ?", audio_quality_options, default='3')
    
    if q_choice == '1': audio_bitrate = '0' # 0 = best
    elif q_choice == '2': audio_bitrate = '192'
    elif q_choice == '3': audio_bitrate = '128'

else: # Vidéo
    video_quality_options = {
        '1': 'Meilleure possible (Best)',
        '2': '1080p',
        '3': '720p',
        '4': '480p'
    }
    # Default: 3 (720p - Moyenne)
    q_choice = get_user_choice("Quelle qualité vidéo ?", video_quality_options, default='3')
    
    if q_choice == '1': video_height = None
    elif q_choice == '2': video_height = 1080
    elif q_choice == '3': video_height = 720
    elif q_choice == '4': video_height = 480

print()

# 4. Sous-titres
sub_options = {
    '1': 'Oui (Français)',
    '2': 'Oui (Anglais)',
    '3': 'Non'
}
# Default: 3 (Non)
sub_choice = get_user_choice("Télécharger les sous-titres ?", sub_options, default='3')
print()

# --- Configuration yt-dlp ---

ydl_opts = {
    'outtmpl': '%(title)s.%(ext)s',
    'quiet': True,
    'no_warnings': True,
    'progress_hooks': [progress_hook],
    
    # Anti-ban / Rate-limit mitigation (Renforcé)
    'sleep_interval_requests': 5, # Augmenté pour éviter 429
    'sleep_interval': 3,
    'max_sleep_interval': 10,
    'ignoreerrors': True, # Continue même si erreur (ex: sous-titres)
    'nocheckcertificate': True,
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    # Tenter de contourner les restrictions
    'extractor_args': {'youtube': {'player_client': ['android', 'web']}},
}

# Configuration Format & Qualité
if format_choice == '1': # Audio MP3
    ydl_opts.update({
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': audio_bitrate if audio_bitrate != '0' else '192',
        }],
    })
else: # Vidéo MP4
    if video_height:
        # Selectionne la meilleure vidéo qui ne dépasse pas la hauteur demandée + meilleur audio
        ydl_opts['format'] = f'bestvideo[height<={video_height}]+bestaudio/best[height<={video_height}]'
    else:
        ydl_opts['format'] = 'bestvideo+bestaudio/best'
    
    ydl_opts['merge_output_format'] = 'mp4'

# Configuration Sous-titres
if sub_choice == '1': # Français
    ydl_opts.update({
        'writesubtitles': True,
        'writeautomaticsub': True,
        'subtitleslangs': ['fr'],
        'embedsubtitles': True,
    })
elif sub_choice == '2': # Anglais
    ydl_opts.update({
        'writesubtitles': True,
        'writeautomaticsub': True,
        'subtitleslangs': ['en'],
        'embedsubtitles': True,
    })
else:
    ydl_opts.update({
        'writesubtitles': False,
        'writeautomaticsub': False,
        'embedsubtitles': False,
    })

# --- Lancement ---
try:
    print(f"{Colors.HEADER}[*] Démarrage du téléchargement...{Colors.ENDC}")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        if info:
            print(f"{Colors.BOLD}Titre : {info.get('title', 'Inconnu')}{Colors.ENDC}")
            print(f"{Colors.BOLD}Chaîne : {info.get('uploader', 'Inconnue')}{Colors.ENDC}")
            print("-" * 30)
            
            ydl.download([video_url])
            print(f"\n{Colors.GREEN}{Colors.BOLD}[+] Opération terminée avec succès !{Colors.ENDC}")
        else:
             print(f"\n{Colors.FAIL}[!] Impossible de récupérer les infos de la vidéo.{Colors.ENDC}")

except Exception as e:
    print(f"\n{Colors.FAIL}[!] Erreur : {e}{Colors.ENDC}")
