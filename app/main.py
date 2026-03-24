from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import articles

# Créer les tables dans la base de données
Base.metadata.create_all(bind=engine)

# Créer l'application FastAPI
app = FastAPI(
    title="Blog API",
    description="API pour gérer les articles d'un blog",
    version="1.0.0"
)

# Configurer CORS (permet à un site web de parler à l'API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclure les routes de l'API
app.include_router(articles.router)

# Route d'accueil
@app.get("/")
def root():
    return {
        "message": "Bienvenue sur l'API Blog",
        "docs": "/docs",
        "redoc": "/redoc"
    }
