# Architecture Diagram

```mermaid
graph TD;
  User[Utilisateur] -->|Web| Frontend(Frontend React)
  Frontend -->|API REST| API(API FastAPI)
  API -->|Lecture/écriture| MongoDB[MongoDB]
  API -->|Chargement/Entraînement| Model[Modèles ML (model_artifacts)]
  Model -->|Exploration/Training| Jupyter[JupyterLab]
  Jupyter -->|Sauvegarde modèles| Model
```

---

Copy and paste this diagram in your README or use [Mermaid Live Editor](https://mermaid-js.github.io/mermaid-live-editor/) to visualize it.
