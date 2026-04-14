# Projet de Collecte et Analyse de Données Météorologiques et de Trafic

## 📋 Description

Ce projet est composé de deux use cases pour la collecte et l'analyse de données météorologiques et de trafic:

### Use Case 1: Extraction Météorologique
- **Single City**: Collecte des données météorologiques pour Casablanca en continu
- **Multi City**: Collecte des données météorologiques pour plusieurs villes (Casablanca, Paris, New York, Tokyo, Cairo)

### Use Case 2: Analyse Trafic-Météo (PostgreSQL)
- Extraction et analyse des données de trafic en bus combinées avec les données météorologiques
- Stockage dans une base de données PostgreSQL
- Extraction planifiée des données

---

## 🏗️ Structure du Projet

```
.
├── .env                     # Variables d'environnement globales
├── .env.example             # Modèle de variables d'environnement
├── requirements.txt         # Dépendances Python
├── .gitignore              # Fichiers ignorés par Git
├── README.md                # Ce fichier
├── useCase1/
│   ├── singleCity/
│   │   ├── data/           # Dossier pour les fichiers CSV générés
│   │   └── extractor.py    # Extraction météo pour une ville
│   └── multiCity/
│       ├── data/           # Dossier pour les fichiers CSV générés
│       ├── extractor.py    # Extraction météo pour plusieurs villes
│       └── mcSchedule.py   # Collecte planifiée multi-villes
└── useCase2/
    ├── data/               # Dossier pour les fichiers CSV générés
    ├── init_database.sql   # Script SQL d'initialisation de la BD
    ├── config.py           # Configuration de connexion BD
    ├── q1_connection.py    # Connexion PostgreSQL
    ├── q2_extraction.py    # Extraction des données
    └── q4_scheduler.py     # Planification des extractions
```

---

## 🔧 Installation

### 1. Créer un environnement virtuel

```bash
python -m venv venv
```

### 2. Activer l'environnement virtuel

**Windows:**
```bash
venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### Configuration globale (.env)

1. Copier `.env.example` en `.env` à la racine du projet:
```bash
copy .env.example .env
```

2. Configurer les paramètres dans le fichier `.env`:
```env
# OpenWeatherMap API Configuration
OPENWEATHER_API_KEY=votre_clé_api

# PostgreSQL Database Configuration
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=5432
DB_NAME=transport_meteo
```

---

### useCase1 - Données Météorologiques

#### Utilisation:

**Single City:**
```bash
cd useCase1/singleCity
python extractor.py
```

**Multi City - Une seule extraction:**
```bash
cd useCase1/multiCity
python extractor.py
```

**Multi City - Collecte planifiée (toutes les minutes):**
```bash
cd useCase1/multiCity
python mcSchedule.py
```

---

### useCase2 - Données Trafic + Météo

#### Initialisation de la base de données

1. Lancer PostgreSQL et exécuter le script SQL:
```bash
psql -U postgres -f useCase2/init_database.sql
```

Ou via psql interactif:
```bash
psql -U postgres
\i useCase2/init_database.sql
```

2. Vérifier la configuration dans `.env`:
```env
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=5432
DB_NAME=transport_meteo
```

#### Utilisation:

**Tester la connexion à la base de données:**
```bash
cd useCase2
python q1_connection.py
```

**Extraire les données:**
```bash
cd useCase2
python q2_extraction.py
```

**Exporter en CSV:**
```bash
cd useCase2
python q3_export_csv.py
```

**Planification automatique (toutes les minutes):**
```bash
cd useCase2
python q4_scheduler.py
```

---

## 📦 Dépendances

- **requests**: Requêtes HTTP pour l'API OpenWeatherMap
- **pandas**: Manipulation et export des données
- **schedule**: Planification des tâches
- **sqlalchemy**: ORM pour la base de données
- **psycopg2-binary**: Driver PostgreSQL
- **python-dotenv**: Gestion des variables d'environnement

---

## 🔐 Sécurité

⚠️ **Important**: Ne jamais commiter le fichier `.env` contenant les secrets!

Ajouter au `.gitignore`:
```
.env
*.csv
__pycache__/
venv/
.DS_Store
```

Le fichier `.env.example` doit être commité pour servir de modèle aux autres développeurs.

---

## 📝 Notes

- Les données sont exportées en fichiers CSV
- Les identifiants de connexion sont gérés via variables d'environnement
- Les tâches planifiées tournent en boucle infinie (utilisez `Ctrl+C` pour arrêter)

---

## 👤 Auteur

Projet de fin d'études - 2026

---

## 📄 Licence

MIT License
