from sqlalchemy import Column, BigInteger, DateTime, ForeignKey, func, UniqueConstraint
from sqlalchemy.orm import relationship
from config.database import Base

class Favorite(Base):
    __tablename__ = "favorites"
    id = Column(BigInteger, primary_key=True, index=True)
    created_at = Column(DateTime, default=func.now())
    user_id = Column(BigInteger, ForeignKey("users.id"))
    product_id = Column(BigInteger, ForeignKey("products.id"))

    # Add unique constraint to avoid duplicates per user/product
    __table_args__ = (UniqueConstraint('user_id', 'product_id', name='_user_product_uc'),)

    user = relationship("User")
    product = relationship("Product")
