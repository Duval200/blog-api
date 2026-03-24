from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from app.database import Base

class Article(Base):
    __tablename__ = "articles"
    
    id = Column(Integer, primary_key=True, index=True)           # Identifiant unique
    title = Column(String(200), nullable=False)                   # Titre (obligatoire)
    content = Column(Text, nullable=False)                        # Contenu (obligatoire)
    author = Column(String(100), nullable=False)                  # Auteur (obligatoire)
    date = Column(DateTime, default=datetime.now)                 # Date de création
    category = Column(String(50))                                 # Catégorie
    tags = Column(String(200))                                    # Tags (stockés comme texte)
