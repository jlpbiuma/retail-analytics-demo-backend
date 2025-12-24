from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# For development, use the database on localhost. For production (docker), use the db service name.
# We'll use an environment variable or a default fallback.
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/retail_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
