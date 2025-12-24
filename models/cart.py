from sqlalchemy import Column, BigInteger, Integer, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class CartItem(Base):
    __tablename__ = "cart_items"
    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, ForeignKey("users.id"))
    product_id = Column(BigInteger, ForeignKey("products.id"))
    quantity = Column(Integer, default=1)

    user = relationship("User")
    product = relationship("Product")
