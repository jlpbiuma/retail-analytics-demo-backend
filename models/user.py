from sqlalchemy import Column, BigInteger, Text, Float, DateTime
from sqlalchemy.orm import relationship
from config.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(BigInteger, primary_key=True, index=True)
    created_at = Column(DateTime)
    name = Column(Text)
    email = Column(Text)
    address = Column(Text)
    city = Column(Text)
    state = Column(Text)
    zip = Column(Text)
    birth_date = Column(Text)
    latitude = Column(Float)
    longitude = Column(Float)
    password = Column(Text)
    source = Column(Text)

    orders = relationship("Order", back_populates="user")
