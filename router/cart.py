from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models import CartItem, Product
from validation import schemas
from typing import List

router = APIRouter(prefix="/cart", tags=["cart"])

@router.get("/", response_model=List[schemas.CartItem])
def get_cart(user_id: int, db: Session = Depends(get_db)):
    return db.query(CartItem).filter(CartItem.user_id == user_id).all()

@router.post("/", response_model=schemas.CartItem)
def add_to_cart(user_id: int, item_in: schemas.CartItemCreate, db: Session = Depends(get_db)):
    # Check if product exists
    product = db.query(Product).filter(Product.id == item_in.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # Check if already in cart
    existing = db.query(CartItem).filter(
        CartItem.user_id == user_id, 
        CartItem.product_id == item_in.product_id
    ).first()
    
    if existing:
        existing.quantity += item_in.quantity
        db.commit()
        db.refresh(existing)
        return existing
    
    new_item = CartItem(
        user_id=user_id, 
        product_id=item_in.product_id, 
        quantity=item_in.quantity
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.delete("/{product_id}")
def remove_from_cart(user_id: int, product_id: int, db: Session = Depends(get_db)):
    item = db.query(CartItem).filter(
        CartItem.user_id == user_id, 
        CartItem.product_id == product_id
    ).first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Item not found in cart")
    
    db.delete(item)
    db.commit()
    return {"message": "Removed from cart"}

@router.delete("/")
def clear_cart(user_id: int, db: Session = Depends(get_db)):
    db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()
    return {"message": "Cart cleared"}
