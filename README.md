# YouTube Downloader (CLI)

Un outil en ligne de commande simple et interactif pour télécharger des vidéos et de l'audio depuis YouTube. Basé sur la puissante bibliothèque `yt-dlp`.

## Fonctionnalités

*   **Téléchargement Vidéo** : Format MP4 (fusion automatique audio/vidéo).
*   **Téléchargement Audio** : Extraction en MP3.
*   **Choix de la Qualité** :
    *   *Vidéo* : Meilleure possible, 1080p, 720p, 480p.
    *   *Audio* : Meilleure possible, 192kbps, 128kbps.
*   **Sous-titres** : Téléchargement et intégration des sous-titres (Français ou Anglais).
*   **Interface Interactive** : Menus simples avec choix par défaut pour une utilisation rapide.
*   **Anti-Ban** : Configuration intégrée pour éviter les limitations de débit de YouTube.
*   **Support d'arguments** : Passez l'URL directement en argument ou laissez-vous guider.

## Technologies Utilisées

*   **[Python](https://www.python.org/)** : Langage de programmation.
*   **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** : Le moteur de téléchargement (fork amélioré de youtube-dl).
*   **PyInstaller** : Pour compiler le script en exécutable autonome.

## Installation et Build

Ce projet est conçu pour être compilé en un exécutable autonome (portable), ne nécessitant pas l'installation de Python sur la machine cible.

### Prérequis
*   **FFmpeg** : Indispensable pour que `yt-dlp` puisse fusionner la meilleure piste vidéo et la meilleure piste audio, ou convertir en MP3.
    *   *Linux* : `sudo apt install ffmpeg` (ou équivalent).
    *   *Windows* : Télécharger et ajouter `ffmpeg.exe` au PATH ou dans le même dossier que l'exécutable.

### Comment construire l'exécutable (Build)

Si vous avez le code source et souhaitez créer votre propre exécutable :

1.  Installez les dépendances :
    ```bash
    pip install yt-dlp pyinstaller
    ```

2.  Lancez la compilation :
    ```bash
    pyinstaller --onefile youtubedl.py
    ```

3.  L'exécutable sera généré dans le dossier `dist/`.

---

## Mode d'emploi

Une fois l'exécutable généré (par exemple `youtubedl` sur Linux ou `youtubedl.exe` sur Windows), voici comment l'utiliser.

### Sur Linux

1.  Ouvrez un terminal.
2.  Rendez le fichier exécutable (si ce n'est pas déjà fait) :
    ```bash
    chmod +x youtubedl
    ```
3.  Lancez le programme :
    *   **Mode interactif** (vous collerez l'URL quand demandé) :
        ```bash
        ./youtubedl
        ```
    *   **Mode direct** (avec l'URL en argument) :
        ```bash
        ./youtubedl "https://www.youtube.com/watch?v=..."
        ```

### Sur Windows

1.  Ouvrez l'invite de commande (cmd) ou PowerShell.
2.  Naviguez vers le dossier contenant `youtubedl.exe`.
3.  Lancez le programme :
    *   **Mode interactif** :
        Double-cliquez simplement sur `youtubedl.exe` ou tapez :
        ```cmd
        youtubedl.exe
        ```
    *   **Mode direct** :
        ```cmd
        youtubedl.exe "https://www.youtube.com/watch?v=..."
        ```

### Utilisation des menus

Le programme vous posera quelques questions simples. Vous pouvez appuyer sur **Entrée** sans rien taper pour choisir l'option par **défaut** (indiquée en vert).

1.  **Format** : Audio ou Vidéo (Défaut : Vidéo).
2.  **Qualité** : Choisissez la résolution ou le bitrate (Défaut : 720p / 128kbps).
3.  **Sous-titres** : Voulez-vous les sous-titres ? (Défaut : Non).

Le téléchargement se lance ensuite avec une barre de progression. Le fichier sera enregistré dans le même dossier que l'exécutable.
