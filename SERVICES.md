# Services Disponibles après le Déploiement

Une fois tous les services démarrés avec `docker-compose up --build`, vous aurez accès à :

## 🔬 JupyterLab
- **URL** : http://localhost:8888
- **Token** : `credit-risk`
- **Utilisation** : 
  - Ouvrir le notebook `jupyter/mgl7811-germancreditreport.ipynb`
  - Analyser les données interactivement
  - Entraîner de nouveaux modèles avec versioning automatique
  - Visualiser les performances des modèles

## 🎨 Frontend React
- **URL** : http://localhost:3000
- **Utilisation** :
  - Interface utilisateur web en français
  - Formulaire interactif pour tester les prédictions
  - Validation en temps réel des données

## 🔧 API Backend
- **URL** : http://localhost:8000
- **Documentation** : http://localhost:8000/docs
- **Utilisation** :
  - Point de terminaison `/predict` pour les prédictions REST
  - Utilise automatiquement la dernière version du modèle
  - Journalisation automatique des prédictions

## 🗄️ MongoDB
- **URL** : localhost:27017
- **Utilisation** :
  - Stockage des données d'entraînement
  - Métadonnées des modèles et versions
  - Journalisation des prédictions