# -- ÉTAPE 1 : BUILD ---
FROM python:3.9-slim as build

# Variables d'environnement
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Crée et définit le répertoire de travail
WORKDIR /app

# Copie le fichier des dépendances et installe les dépendances
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# --- ÉTAPE 2 : RUNTIME ---
FROM python:3.9-slim

# Crée le répertoire de travail
WORKDIR /app

# Copie l'environnement et le code
COPY --from=build /usr/local/lib/python3.9/site-packages /usr/local/lib/python3.9/site-packages
COPY --from=build /usr/local/bin /usr/local/bin
COPY . /app

# Port exposé par l'API
EXPOSE 8000

# Commande de démarrage du serveur en production (Gunicorn + Uvicorn workers)
# Cette commande lance 4 workers (ajustable) pour utiliser les cœurs de la machine
CMD ["gunicorn", "src.api.main:app", \
     "--workers", "4", \
     "--worker-class", "uvicorn.workers.UvicornWorker", \
     "--bind", "0.0.0.0:8000", \
     "--log-level", "info"]