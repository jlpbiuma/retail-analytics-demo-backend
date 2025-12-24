from sqlalchemy import Column, Integer, BigInteger, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(BigInteger, primary_key=True, index=True)
    created_at = Column(DateTime)
    user_id = Column(BigInteger, ForeignKey("users.id"))
    product_id = Column(BigInteger, ForeignKey("products.id"))
    discount = Column(Float)
    quantity = Column(Integer)
    subtotal = Column(Float)
    tax = Column(Float)
    total = Column(Float)

    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")
