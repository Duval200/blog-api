from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Schéma pour créer un article
class ArticleCreate(BaseModel):
    title: str
    content: str
    author: str
    category: Optional[str] = None
    tags: Optional[str] = None

# Schéma pour modifier un article (tous les champs sont optionnels)
class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[str] = None

# Schéma pour lire un article (avec ID et date)
class ArticleResponse(ArticleCreate):
    id: int
    date: datetime
    
    class Config:
        from_attributes = True  # Permet de convertir l'objet BD en JSON
