# Yves-Mehdi-PythonProjetB2CS2

# 📚 Projet Python - Scraping de "Books to Scrape"

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Web Scraping](https://img.shields.io/badge/Web-Scraping-orange)
![Pandas](https://img.shields.io/badge/Data-Analysis-green)

Projet de web scraping et d'analyse de données du site [Books to Scrape](http://books.toscrape.com/), réalisé dans le cadre du cours Python.

## 🎯 Objectifs du Projet

- **Scraping complet** : Extraire les données livres, catégories et images
- **Analyse de données** : Explorer et visualiser les données collectées
- **Architecture modulaire** : Code organisé et maintenable
- **Gestion de projet** : Versionning avec Git/GitHub

## 📁 Structure du Projet
Yves-Mehdi-PythonProjetB2CS2/
├── scripts/ # Code source Python
│ ├── scrape.py # Script principal de scraping
│ ├── parsers.py # Fonctions d'extraction HTML
│ ├── utils.py # Utilitaires (CSV, téléchargement)
│ └── settings.py # Configuration et constantes
├── notebooks/ # Analyses Jupyter
│ └── analysis.ipynb # Exploration des données
├── outputs/ # Données générées
│ ├── csv/ # Fichiers CSV des livres par catégorie
│ ├── images/ # Images téléchargées des livres
│ └── analysis/ # Rapports et données nettoyées
├── data/ # Données brutes (optionnel)
├── requirements.txt # Dépendances Python
└── README.md # Ce fichier


## 🚀 Installation et Utilisation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de packages Python)

### 1. Installation des dépendances

```bash
pip install -r requirements.txt
