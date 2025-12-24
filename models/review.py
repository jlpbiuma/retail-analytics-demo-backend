from sqlalchemy import Column, Integer, BigInteger, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class Review(Base):
    __tablename__ = "reviews"
    id = Column(BigInteger, primary_key=True, index=True)
    created_at = Column(DateTime)
    reviewer = Column(Text)
    product_id = Column(BigInteger, ForeignKey("products.id"))
    rating = Column(Integer)
    body = Column(Text)

    product = relationship("Product", back_populates="reviews")
