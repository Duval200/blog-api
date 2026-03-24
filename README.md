

````markdown
#  Blog API - FastAPI

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)

Une API RESTful robuste et performante pour la gestion d'articles de blog, conçue avec **FastAPI** et **SQLAlchemy**. Ce projet a été réalisé dans le cadre de l'UE **INF222**.

##  Sommaire
- [Description](#-description)
- [Fonctionnalités](#-fonctionnalités)
- [Installation](#-installation)
- [Structure du Projet](#-structure-du-projet)
- [Utilisation](#-utilisation)
- [Documentation](#-documentation)
- [Auteur](#-auteur)

---

##  Description
Cette API permet de gérer le cycle de vie complet d'un article de blog. Elle utilise une base de données **SQLite** pour la persistance des données et **Pydantic** pour une validation stricte des schémas d'entrée/sortie.

##  Fonctionnalités
-  **CRUD Complet** : Création, Lecture, Mise à jour et Suppression d'articles.
-  **Recherche Avancée** : Recherche textuelle dans les titres et le contenu.
-  **Filtrage Intelligent** : Filtres par catégorie et par auteur via paramètres de requête.
-  **Validation de données** : Gestion des erreurs 400 pour les champs obligatoires.
-  **Auto-Documentation** : Swagger UI et ReDoc intégrés nativement.

---

##  Installation

### . Clonage et Configuration
```bash
# Cloner le projet
git clone [https://github.com/votre-nom/blog-api.git](https://github.com/votre-nom/blog-api.git)
cd blog-api

# Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Installer les dépendances
pip install fastapi uvicorn sqlalchemy pydantic python-multipart
````

### 3\. Lancement

```bash
uvicorn app.main:app --reload
```

L'API sera disponible sur : `http://127.0.0.1:8000`

-----

##  Structure du Projet

```text
blog-api/
├── app/
│   ├── models/          # Modèles de base de données (SQLAlchemy)
│   ├── routes/          # Définition des points d'entrée (Endpoints)
│   ├── database.py      # Configuration de la session DB
│   ├── main.py          # Initialisation de FastAPI
│   └── schemas.py       # Modèles de validation (Pydantic)
├── blog.db              # Base SQLite (générée au premier lancement)
└── README.md            # Documentation
```

-----

## Utilisation (Exemples)

### Créer un article (`POST /api/articles`)

```bash
curl -X 'POST' 'http://localhost:8000/api/articles' \
-H 'Content-Type: application/json' \
-d '{
  "title": "Introduction à FastAPI",
  "content": "FastAPI est un framework moderne et rapide...",
  "author": "NANG ANDRE DUVAL",
  "category": "Programmation",
  "tags": "python,backend,api"
}'
```

### Rechercher un article (`GET /api/articles/search`)

```bash
curl 'http://localhost:8000/api/articles/search?query=python'
```

-----

##  Documentation

L'un des points forts de ce projet est la documentation interactive générée automatiquement :

  * **Swagger UI (Interactif)** : [http://localhost:8000/docs](https://www.google.com/search?q=http://localhost:8000/docs) - Permet de tester les routes directement depuis le navigateur.
  * **ReDoc** : [http://localhost:8000/redoc](https://www.google.com/search?q=http://localhost:8000/redoc) - Documentation propre et structurée pour la lecture.

-----

##  Auteur

**NANG ANDRE DUVAL**

  * **Filière** : Informatique (ICT4D) / Génie Logiciel
  * **Établissement** : Université de Yaoundé I
  * **UE** : INF222 - Développement Backend
  * **Projet** : TAF 1 - Mars 2026

-----

*Développé avec passion pour le Backend.*

```

---
