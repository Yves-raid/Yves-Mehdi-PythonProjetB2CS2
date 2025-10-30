# utils.py
import csv
import requests
import os
from pathlib import Path
from urllib.parse import urljoin
from settings import HEADERS

def ensure_directory(path):
    """Crée le répertoire s'il n'existe pas"""
    Path(path).mkdir(parents=True, exist_ok=True)

def write_csv(data, filename, fieldnames=None):
    """Écrit des données dans un fichier CSV"""
    ensure_directory(os.path.dirname(filename))
    
    if not fieldnames and data:
        fieldnames = data[0].keys()
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in data:
            writer.writerow(row)

def download_file(url, filepath):
    """Télécharge un fichier depuis une URL"""
    try:
        response = requests.get(url, headers=HEADERS, stream=True)
        response.raise_for_status()
        
        ensure_directory(os.path.dirname(filepath))
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return True
    except Exception as e:
        print(f"Erreur téléchargement {url}: {e}")
        return False

def clean_filename(filename):
    """Nettoie un nom de fichier"""
    return "".join(c for c in filename if c.isalnum() or c in (' ', '-', '_')).rstrip()