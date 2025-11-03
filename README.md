[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/xM5vn9v-)

# Guide de Compilation et Déploiement du Projet

## Auteur
**Nom : Richard Day Santiago Soto**

## Description
Ce projet est une plateforme complète d'analyse et de prédiction des risques de crédit, utilisant JupyterLab pour l'analyse interactive, FastAPI pour l'API de prédiction, MongoDB pour le stockage des données, et React pour l'interface utilisateur. Le système inclut un versioning automatique des modèles ML et une architecture de microservices containerisée.

## Architecture du Projet
L'architecture choisie repose sur les principes suivants :

1. **🔬 JupyterLab comme Source Principale** :
   - JupyterLab est l'environnement principal pour l'analyse des données et l'entraînement des modèles.
   - Notebook interactif avec accès direct à MongoDB et au système de versioning.
   - Permet l'expérimentation rapide et la documentation du processus d'analyse.

2. **📦 Système de Versioning Automatique** :
   - Les modèles sont automatiquement versionnés (v1, v2, v3, etc.) lors de la sauvegarde.
   - L'API utilise toujours la dernière version disponible automatiquement.
   - Historique complet des modèles avec métadonnées dans MongoDB.

3. **🏗️ Architecture Microservices** :
   - **JupyterLab** : Analyse et entraînement des modèles
   - **API FastAPI** : Service de prédiction REST
   - **Frontend React** : Interface utilisateur web
   - **MongoDB** : Base de données pour les données et métadonnées

4. **🔄 Intégration Continue ML** :
   - Le notebook JupyterLab peut entraîner de nouveaux modèles à tout moment.
   - L'API détecte automatiquement et utilise les nouveaux modèles.
   - Pas besoin de redéployer l'API pour utiliser un nouveau modèle.

5. **🎨 Interface Utilisateur Moderne** :
   - Frontend React avec formulaire intuitif en français.
   - Validation en temps réel et design responsive.
   - Communication avec l'API backend via Axios.

6. **🗄️ Persistence et Traçabilité** :
   - MongoDB stocke les données d'entraînement et les métadonnées des modèles.
   - Journalisation complète des prédictions et des performances des modèles.
   - Suivi de l'historique des versions et des métriques.

## Prérequis
Avant de commencer, assurez-vous d'avoir les outils suivants installés sur votre machine :

- Docker et Docker Compose
- Python 3.9
- Un éditeur de texte ou IDE (comme VS Code)

## Étapes pour Compiler et Déployer

### 1. Cloner le Référentiel
Clonez le projet depuis le dépôt GitHub :
```bash
git clone https://github.com/uqam-lomagnin/mgl7320-20253-perso-docker-RDSS1704.git
cd mgl7320-20253-perso-docker-RDSS1704
```

### 2. Configurer les Variables d'Environnement
Créez un fichier `.env` à la racine du projet et configurez les variables nécessaires, comme les informations de connexion à MongoDB.

### 3. Construire et Lancer les Conteneurs
Utilisez Docker Compose pour construire et lancer les conteneurs :

**🔇 Version Silencieuse (Recommandée):**
```bash
docker-compose up --build -d
```

**📊 Version avec Logs (Développement):**
```bash
docker-compose up --build
```

> **Note :** Le flag `-d` (detached) exécute les conteneurs en arrière-plan sans afficher les logs détaillés de démarrage.

### 4. Vérifier le Déploiement
Assurez-vous que les conteneurs sont en cours d'exécution :
```bash
docker ps
```
Les services seront accessibles aux adresses suivantes :
- **🔬 JupyterLab** : `http://localhost:8888` (Environnement d'analyse et entraînement)
- **🚀 API Backend** : `http://localhost:8000` (Service de prédiction REST)
- **📋 Documentation API** : `http://localhost:8000/docs` (Swagger UI interactif)
- **🎨 Interface Frontend** : `http://localhost:3000` (Application web utilisateur)
- **🗄️ MongoDB** : `localhost:27017` (Base de données)

### 5. Utiliser l'Application

#### Option 1 : JupyterLab (Développement et Analyse) 🔬
Accédez à JupyterLab à `http://localhost:8888` pour :
- **📊 Analyser les données** avec le notebook `mgl7811-germancreditreport.ipynb`
- **🤖 Entraîner de nouveaux modèles** avec versioning automatique (v1, v2, v3...)
- **📈 Visualiser les performances** et l'importance des caractéristiques
- **💾 Sauvegarder automatiquement** les modèles dans `model_artifacts/`
- **🔄 Intégration directe** avec MongoDB et l'infrastructure du projet

#### Option 2 : Interface Web (Utilisateurs Finaux) 🎨
Accédez à l'interface web à `http://localhost:3000` et utilisez :
- **📝 Formulaire intuitif en français** pour soumettre une demande de crédit
- **✅ Validation en temps réel** des champs de saisie  
- **📊 Résultats instantanés** avec explication de la décision
- **📱 Design responsive** compatible mobile et desktop

#### Option 3 : API Directe (Intégration) 🚀
- **📋 Documentation Swagger** : `http://localhost:8000/docs` (interface interactive)
- **🔗 Endpoint principal** : `POST http://localhost:8000/predict`
- **📊 Status de l'API** : `GET http://localhost:8000/` (informations sur le modèle actuel)

Utilisez un outil comme Postman ou cURL pour tester les points de terminaison de l'API. Par exemple :
```bash
curl --location 'http://localhost:8000/predict' \
--header 'Content-Type: application/json' \
--data '{
    "Age": 21,
    "Sex": "female", 
    "Job": 1,
    "Housing": "free",
    "Saving_accounts": "little",
    "Checking_account": "unknown",
    "Credit_amount": 5000,
    "Duration": 48,
    "Purpose": "radio/TV"
}'
```

### 6. Services et Ports

| Service | Port | URL | Description |
|---------|------|-----|-------------|
| **JupyterLab** | 8888 | http://localhost:8888 | Environnement d'analyse et entraînement interactif |
| **API FastAPI** | 8000 | http://localhost:8000 | Service REST de prédiction de risque crédit |
| **Swagger UI** | 8000 | http://localhost:8000/docs | Documentation interactive de l'API |
| **Frontend React** | 3000 | http://localhost:3000 | Interface utilisateur web |
| **MongoDB** | 27017 | localhost:27017 | Base de données pour stockage des données |

### 7. Workflow de Développement ML

1. **📊 Analyse dans JupyterLab** : Ouvrez le notebook `mgl7811-germancreditreport.ipynb`
2. **🔧 Entraînement** : Exécutez les cellules pour explorer les données et entraîner des modèles
3. **💾 Sauvegarde** : Le modèle est automatiquement sauvegardé avec versioning (v1, v2, v3...)
4. **🚀 Déploiement** : L'API utilise automatiquement la dernière version sans redémarrage
5. **🧪 Test** : Testez les prédictions via l'interface web ou l'API

### 8. Système de Versioning des Modèles

- **🤖 Versioning Automatique** : Les modèles sont sauvegardés avec incrémentation automatique (v1, v2, v3...)
- **🔄 Détection Automatique** : L'API charge automatiquement le modèle de version la plus élevée
- **📊 Métadonnées** : Chaque modèle inclut ses métriques (accuracy, timestamp, features utilisées)
- **📂 Organisation** : Tous les modèles sont stockés dans `/model_artifacts/`
- **🔃 Fallback** : Si aucun modèle versionné n'existe, utilisation de `final_model.pkl`

### 9. Monitoring et Journalisation
- Les prédictions sont journalisées dans MongoDB avec timestamps
- Les métadonnées des modèles (performances, hyperparamètres) sont stockées
- Suivi des versions des modèles et de leur utilisation

## Structure du Projet

```
credit-risk-project/
├── .gitignore                    # Ignore les logs, fichiers .pyc, environnements virtuels et modèles
├── Dockerfile                    # API Backend (FastAPI + Gunicorn)
├── docker-compose.yml            # Orchestration complète (API, Frontend, JupyterLab, MongoDB)
├── requirements.txt              # Dépendances API (FastAPI, scikit-learn, pymongo, gunicorn, etc.)
├── requirements-jupyter.txt      # Dépendances JupyterLab (pandas, seaborn, plotly, etc.)
├── config.py                     # Configuration et variables d'environnement
│
├── data/
│   └── german_credit_data.csv    # Jeu de données original pour ingestion initiale
│
├── jupyter/                      # Service JupyterLab
│   ├── Dockerfile               # Image JupyterLab avec dépendances ML
│   └── mgl7811-germancreditreport.ipynb # Notebook principal d'analyse et entraînement
│
├── frontend/                     # Application React (Interface utilisateur)
│   ├── Dockerfile               # Frontend React + Nginx
│   ├── nginx.conf            # Configuration Nginx pour servir l'application React
│   ├── package.json          # Dépendances Node.js et scripts
│   ├── public/
│   │   └── index.html        # Template HTML principal
│   └── src/
│       ├── App.js            # Composant principal React
│       ├── index.js          # Point d'entrée de l'application
│       ├── components/
│       │   ├── CreditRiskForm.js  # Formulaire d'évaluation de crédit
│       │   └── CreditRiskForm.css # Styles pour le formulaire
│       └── styles/
│           ├── App.css       # Styles pour l'application principale
│           └── index.css     # Styles globaux
│
├── model_artifacts/
│   ├── credit_risk_model_v1.pkl      # Modèles avec versioning automatique (v1, v2, v3...)
│   ├── credit_risk_model_v2.pkl      # L'API utilise automatiquement la dernière version
│   ├── credit_risk_model_v1_metadata.txt  # Métadonnées des modèles (accuracy, timestamp, etc.)
│   └── final_model.pkl               # Modèle de fallback initial
│
├── src/
│   ├── __init__.py
│
│   # 1. Couche de Données (Faible Couplage)
│   ├── db/
│   │   ├── db_connector.py  # Connexion Singleton/Pool à MongoDB
│   │   └── db_operations.py # Logique DAO : fetch_training_data, log_prediction, get_model_metadata
│
│   # 2. Couche de Configuration Initiale
│   ├── setup/
│   │   └── data_ingestion.py  # Script ONE-TIME : CSV -> Nettoyage -> MongoDB (Collection : credit_data)
│
   # 3. Couche du Modèle et Logique Métier
   ├── model/
   │   ├── version_manager.py   # Gestionnaire de versions automatique des modèles
   │   ├── train.py            # Script : Entraîne et sauvegarde avec versioning automatique
   │   ├── predictor.py        # Classe : Charge automatiquement la dernière version du modèle
   │   ├── preprocessor.py     # Pipeline de préprocessing des données
   │   └── model_candidates.py # Définition des modèles candidats
│
│   # 4. Couche d'Interface et Application
│   └── api/
│       └── main.py          # 🌐 FastAPI/Flask avec Uvicorn : Définit le point de terminaison /predict, appelle predictor.py et journalise la requête (via db_operations).
│
└── tests/
    ├── __init__.py
    ├── unit/
    │   ├── test_db_connector.py  # Teste le Singleton et la configuration de la connexion
    │   └── test_data_prep.py     # Teste les fonctions de nettoyage et de pré-traitement des données
    └── integration/
        └── test_api.py           # Teste le point de terminaison /predict avec un client MongoDB de test (mock)
```

## Dépannage
- **Erreur : `gunicorn: not found`**
  Assurez-vous que le binaire `gunicorn` est correctement copié dans l'image Docker.
- **Connexion à MongoDB échouée**
  Vérifiez que MongoDB est en cours d'exécution et que les informations de connexion sont correctes.
- **Interface frontend inaccessible**
  Vérifiez que le conteneur frontend est en cours d'exécution et que le port 3000 n'est pas utilisé par une autre application.
- **Erreurs CORS**
  Si vous rencontrez des erreurs CORS, vérifiez que l'API est configurée pour accepter les requêtes depuis le frontend.

## Commandes Utiles

### Arrêter les Services
```bash
docker-compose down
```

### Reconstruire et Relancer
```bash
# Reconstruir todo (silencioso)
docker-compose up --build -d

# Reconstruir solo un servicio específico (silencioso)
docker-compose up --build -d credit-risk-api

# Con logs visibles (desarrollo)
docker-compose up --build
```

### Voir les Logs
```bash
# Logs de tous les services
docker-compose logs

# Logs d'un service spécifique
docker-compose logs jupyterlab        # JupyterLab service
docker-compose logs credit-risk-api   # API FastAPI service  
docker-compose logs credit-risk-frontend # React Frontend service
docker-compose logs mongodb          # MongoDB service
```

### Inserción Automática de Datos en MongoDB
```bash
# Los datos se insertan automáticamente al ejecutar el notebook
# No requiere comandos adicionales - se ejecuta automáticamente
```

### Accéder à MongoDB
```bash
docker exec -it credit_risk_mongo_db mongosh
```

## Auteur
Ce projet a été réalisé dans le cadre du cours 2MGL7320 à l'UQAM.
