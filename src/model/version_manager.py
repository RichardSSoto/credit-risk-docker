import os
import re
import glob
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)

class ModelVersionManager:
    """
    Gestionnaire de versions pour les modèles ML.
    Gère le versioning automatique (v1, v2, v3, etc.) et la sélection de la dernière version.
    """
    
    def __init__(self, artifacts_dir: str = None):
        if artifacts_dir is None:
            # Usar la ruta absoluta dentro del contenedor o la ruta local
            if os.path.exists("/app/model_artifacts"):
                artifacts_dir = "/app/model_artifacts"
            else:
                artifacts_dir = "model_artifacts"
        self.artifacts_dir = artifacts_dir
        self.ensure_artifacts_dir()
    
    def ensure_artifacts_dir(self):
        """Assure que le répertoire des artefacts existe."""
        os.makedirs(self.artifacts_dir, exist_ok=True)
    
    def get_next_version(self) -> str:
        """
        Retourne la prochaine version disponible (v1, v2, v3, etc.).
        """
        existing_versions = self.get_all_versions()
        if not existing_versions:
            return "v1"
        
        # Extraire les numéros de version et trouver le maximum
        version_numbers = []
        for version in existing_versions:
            match = re.match(r'v(\d+)', version)
            if match:
                version_numbers.append(int(match.group(1)))
        
        if version_numbers:
            next_number = max(version_numbers) + 1
            return f"v{next_number}"
        else:
            return "v1"
    
    def get_all_versions(self) -> list:
        """
        Retourne toutes les versions de modèles existantes.
        """
        pattern = os.path.join(self.artifacts_dir, "credit_risk_model_v*.pkl")
        model_files = glob.glob(pattern)
        
        versions = []
        for file_path in model_files:
            filename = os.path.basename(file_path)
            # Extraire la version du nom de fichier (ex: credit_risk_model_v1.pkl -> v1)
            match = re.search(r'credit_risk_model_(v\d+)\.pkl', filename)
            if match:
                versions.append(match.group(1))
        
        # Trier les versions numériquement
        versions.sort(key=lambda x: int(re.match(r'v(\d+)', x).group(1)))
        return versions
    
    def get_latest_version(self) -> Optional[str]:
        """
        Retourne la dernière version disponible ou None si aucune n'existe.
        """
        versions = self.get_all_versions()
        return versions[-1] if versions else None
    
    def get_model_path(self, version: str) -> str:
        """
        Retourne le chemin complet vers un modèle spécifique.
        """
        return os.path.join(self.artifacts_dir, f"credit_risk_model_{version}.pkl")
    
    def get_latest_model_path(self) -> Optional[str]:
        """
        Retourne le chemin vers le dernier modèle ou None si aucun n'existe.
        """
        latest_version = self.get_latest_version()
        if latest_version:
            return self.get_model_path(latest_version)
        return None
    
    def save_model_with_version(self, model, custom_version: str = None) -> str:
        """
        Sauvegarde un modèle avec versioning automatique.
        
        Args:
            model: Le modèle à sauvegarder
            custom_version: Version personnalisée (optionnel)
        
        Returns:
            Le chemin où le modèle a été sauvegardé
        """
        import joblib
        
        version = custom_version if custom_version else self.get_next_version()
        model_path = self.get_model_path(version)
        
        joblib.dump(model, model_path)
        logging.info(f"Modèle sauvegardé : {model_path}")
        
        return model_path
    
    def list_models(self) -> dict:
        """
        Retourne un dictionnaire avec toutes les versions et leurs chemins.
        """
        versions = self.get_all_versions()
        return {version: self.get_model_path(version) for version in versions}

# Instance globale pour faciliter l'utilisation
model_version_manager = ModelVersionManager()