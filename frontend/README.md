# Frontend - Évaluation de Risque de Crédit

Ce répertoire contient l'application React qui fournit une interface utilisateur pour le système d'évaluation de risque de crédit.

## Caractéristiques

- **Formulaire Intuitif** : Interface moderne avec validation en temps réel
- **Design Responsive** : Adaptable à différentes tailles d'écran
- **UX Optimisée** : Champs organisés stratégiquement pour faciliter l'utilisation
- **Retour Visuel** : Indicateurs clairs de succès, d'erreur et de chargement

## Structure

```
frontend/
├── Dockerfile              # Construction multi-étapes avec nginx
├── nginx.conf              # Configuration du serveur web
├── package.json            # Dépendances et scripts Node.js
├── public/
│   └── index.html          # Modèle HTML principal
└── src/
    ├── App.js              # Composant principal
    ├── index.js            # Point d'entrée
    ├── components/
    │   ├── CreditRiskForm.js   # Formulaire principal
    │   └── CreditRiskForm.css  # Styles du formulaire
    └── styles/
        ├── App.css         # Styles de l'application
        └── index.css       # Styles globaux
```

## Dépendances Principales

- **React 18** : Framework d'interface utilisateur
- **Axios** : Client HTTP pour communiquer avec l'API
- **React Hook Form** : Gestion des formulaires avec validation
- **CSS Custom Properties** : Système de design modulaire

## Développement Local

Pour exécuter en mode développement (hors Docker) :

```bash
cd frontend
npm install
npm start
```

L'application sera disponible sur `http://localhost:3000`

## Construction pour Production

Le Dockerfile utilise une construction multi-stage :
1. **Étape 1** : Construction de l'application React
2. **Étape 2** : Servir avec nginx en production

## Configuration de Proxy

Le fichier `nginx.conf` est configuré pour :
- Servir les fichiers statiques de React
- Proxy des appels API vers `/api/*` vers le backend
- Gestion des routes SPA (Single Page Application)

## Champs du Formulaire

Le formulaire inclut les champs suivants organisés en sections :

### Informations Personnelles
- **Âge** : Nombre (18-100 ans)
- **Sexe** : Sélecteur (Masculin/Féminin)
- **Catégorie Professionnelle** : Sélecteur avec options professionnelles

### Informations Financières
- **Montant du Crédit** : Nombre (€250-€50,000)
- **Durée** : Nombre (6-72 mois)
- **Objectif** : Sélecteur avec multiples options

### Informations Bancaires
- **Situation de Logement** : Sélecteur (Propriétaire/Locataire/Hébergé)
- **Compte d'Épargne** : Sélecteur avec plages de solde
- **Compte Courant** : Sélecteur avec plages de solde

## Validation

- Validation en temps réel utilisant React Hook Form
- Messages d'erreur informatifs
- Champs obligatoires clairement marqués
- Restrictions de valeur appropriées

## Réponse de l'API

Le formulaire attend une réponse de l'API au format :

```json
{
  "prediction": "good" | "bad",
  "model_version": "v1.0",
  "latency_ms": "123.45",
  "confidence": 0.85
}
```