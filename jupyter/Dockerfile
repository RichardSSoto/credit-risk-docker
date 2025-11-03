# -- ÉTAPE 1 : BUILD ---
FROM jupyter/datascience-notebook:latest

# Passer à l'utilisateur root pour les installations
USER root

# Installer les dépendances système nécessaires
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Revenir à l'utilisateur jupyter
USER jovyan

# Créer le répertoire de travail
WORKDIR /home/jovyan/work

# Copier le fichier requirements et installer les dépendances Python
COPY requirements-jupyter.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements-jupyter.txt

# Variables d'environnement pour MongoDB
ENV MONGO_HOST=mongodb
ENV MONGO_PORT=27017
ENV MONGO_DB_NAME=credit_db

# Exposer le port JupyterLab
EXPOSE 8888

# Commande de démarrage avec token personnalisé pour faciliter l'accès
CMD ["start-notebook.sh", "--NotebookApp.token='credit-risk'", "--NotebookApp.password=''"]