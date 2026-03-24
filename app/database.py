from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite utilise un fichier local "blog.db"
SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

# Créer le moteur de connexion
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Créer une usine à sessions (pour parler à la BD)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe de base pour les modèles
Base = declarative_base()
