from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List

from app.database import SessionLocal
from app.models.article import Article
from app.schemas import ArticleCreate, ArticleUpdate, ArticleResponse

router = APIRouter()

# Fonction pour obtenir une session BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST /api/articles - Créer un article
@router.post("/api/articles", response_model=ArticleResponse, status_code=201)
def create_article(article: ArticleCreate, db: Session = Depends(get_db)):
    # Valider les données
    if not article.title or not article.title.strip():
        raise HTTPException(status_code=400, detail="Le titre ne peut pas être vide")
    if not article.author or not article.author.strip():
        raise HTTPException(status_code=400, detail="L'auteur est obligatoire")
    
    # Créer l'article en BD
    db_article = Article(
        title=article.title,
        content=article.content,
        author=article.author,
        category=article.category,
        tags=article.tags
    )
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

# GET /api/articles - Lire tous les articles (avec filtres)
@router.get("/api/articles", response_model=List[ArticleResponse])
def get_articles(
    category: Optional[str] = None,
    author: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Article)
    
    if category:
        query = query.filter(Article.category == category)
    if author:
        query = query.filter(Article.author == author)
    
    return query.all()

# GET /api/articles/{id} - Lire un article spécifique
@router.get("/api/articles/{article_id}", response_model=ArticleResponse)
def get_article(article_id: int, db: Session = Depends(get_db)):
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return article

# PUT /api/articles/{id} - Modifier un article
@router.put("/api/articles/{article_id}", response_model=ArticleResponse)
def update_article(article_id: int, article_update: ArticleUpdate, db: Session = Depends(get_db)):
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    
    # Mettre à jour uniquement les champs fournis
    update_data = article_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(article, field, value)
    
    db.commit()
    db.refresh(article)
    return article

# DELETE /api/articles/{id} - Supprimer un article
@router.delete("/api/articles/{article_id}", status_code=200)
def delete_article(article_id: int, db: Session = Depends(get_db)):
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    
    db.delete(article)
    db.commit()
    return {"message": f"Article {article_id} supprimé avec succès"}

# GET /api/articles/search - Rechercher des articles
@router.get("/api/articles/search", response_model=List[ArticleResponse])
def search_articles(query: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    articles = db.query(Article).filter(
        (Article.title.contains(query)) | (Article.content.contains(query))
    ).all()
    return articles
