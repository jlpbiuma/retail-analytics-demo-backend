from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models import Favorite, Product
from validation import schemas
from typing import List

router = APIRouter(prefix="/favorites", tags=["favorites"])

@router.get("/", response_model=List[schemas.Favorite])
def get_favorites(user_id: int, db: Session = Depends(get_db)):
    favorites = db.query(Favorite).filter(Favorite.user_id == user_id).all()
    return favorites

@router.post("/", response_model=schemas.Favorite)
def add_favorite(user_id: int, favorite_in: schemas.FavoriteCreate, db: Session = Depends(get_db)):
    # Check if already exists
    existing = db.query(Favorite).filter(
        Favorite.user_id == user_id, 
        Favorite.product_id == favorite_in.product_id
    ).first()
    if existing:
        return existing
    
    # Check if product exists
    product = db.query(Product).filter(Product.id == favorite_in.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    new_favorite = Favorite(user_id=user_id, product_id=favorite_in.product_id)
    db.add(new_favorite)
    db.commit()
    db.refresh(new_favorite)
    return new_favorite

@router.delete("/{product_id}")
def remove_favorite(user_id: int, product_id: int, db: Session = Depends(get_db)):
    favorite = db.query(Favorite).filter(
        Favorite.user_id == user_id, 
        Favorite.product_id == product_id
    ).first()
    if not favorite:
        raise HTTPException(status_code=404, detail="Favorite not found")
    
    db.delete(favorite)
    db.commit()
    return {"message": "Removed from favorites"}
