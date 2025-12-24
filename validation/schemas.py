from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class ProductBase(BaseModel):
    created_at: Optional[datetime]
    category: Optional[str]
    ean: Optional[str]
    price: Optional[float]
    quantity: Optional[int]
    rating: Optional[float]
    title: Optional[str]
    vendor: Optional[str]

class Product(ProductBase):
    id: int
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    created_at: Optional[datetime]
    name: Optional[str]
    email: Optional[str]
    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    zip: Optional[str]
    birth_date: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]
    source: Optional[str]

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str

class User(UserBase):
    id: int
    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    created_at: Optional[datetime]
    user_id: Optional[int]
    product_id: Optional[int]
    discount: Optional[float]
    quantity: Optional[int]
    subtotal: Optional[float]
    tax: Optional[float]
    total: Optional[float]

class Order(OrderBase):
    id: int
    product: Optional[Product]
    class Config:
        from_attributes = True

class ReviewBase(BaseModel):
    created_at: Optional[datetime]
    reviewer: Optional[str]
    product_id: Optional[int]
    rating: Optional[int]
    body: Optional[str]

class Review(ReviewBase):
    id: int
    class Config:
        from_attributes = True

class DashboardStats(BaseModel):
    total_sales: float
    total_orders: int
    total_products: int
    total_users: int

class FavoriteBase(BaseModel):
    product_id: int

class FavoriteCreate(FavoriteBase):
    pass

class Favorite(FavoriteBase):
    id: int
    user_id: int
    created_at: datetime
    product: Optional[Product]
    class Config:
        from_attributes = True

class CartItemBase(BaseModel):
    product_id: int
    quantity: int = 1

class CartItemCreate(CartItemBase):
    pass

class CartItem(CartItemBase):
    id: int
    user_id: int
    product: Optional[Product]
    class Config:
        from_attributes = True
