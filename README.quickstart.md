# Credit Risk Classifier MGL7320

[![CI](https://github.com/RichardSSoto/credit-risk-docker/actions/workflows/ci.yml/badge.svg)](https://github.com/RichardSSoto/credit-risk-docker/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

> **English summary below**

## Présentation
Plateforme complète d'analyse et de prédiction du risque de crédit, basée sur microservices (FastAPI, React, MongoDB, JupyterLab) avec versioning automatique des modèles ML, CI/CD, et interface moderne.

---

## 🚀 Démo rapide

1. **Cloner le repo**
2. **Configurer `.env`** (voir exemple dans README principal)
3. **Lancer tout** :
```bash
docker-compose up --build -d
```
4. **Accéder à :**
   - Frontend : http://localhost:3000
   - API : http://localhost:8000/docs
   - JupyterLab : http://localhost:8888

---

## 🏗️ Architecture (schéma)

```mermaid
graph TD;
  A[Utilisateur] -->|Web| B(Frontend React)
  B -->|API REST| C(API FastAPI)
  C -->|Lecture/écriture| D[MongoDB]
  C -->|Chargement/Entraînement| E[Modèles ML (model_artifacts)]
  E -->|Exploration/Training| F[JupyterLab]
  F -->|Sauvegarde modèles| E
```

---

## 📸 Aperçu visuel

![Capture d'écran Frontend](frontend/public/screenshot.png)

---

## 📦 Fonctionnalités principales
- Prédiction de risque de crédit (API REST, interface web)
- Versioning automatique des modèles ML
- Orchestration Docker Compose (API, Frontend, Jupyter, MongoDB)
- CI/CD (lint, tests backend/frontend)
- Documentation Swagger
- Journalisation des prédictions et traçabilité

---

## 📄 Documentation complète
Voir le [README.md principal](README.md) pour :
- Structure détaillée du projet
- Exemples d'utilisation API et interface
- Dépannage et commandes utiles
- Workflow ML et versioning

---

## License
MIT © 2025 Richard Day Santiago Soto
