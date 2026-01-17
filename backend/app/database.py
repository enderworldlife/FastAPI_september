
from sqlalchemy import craete_engine
from sqlalchemy.ext import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

engine = craete_engine(
    settings.database_url,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = sessionmaker()
    try:
        yield db
    finally:
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine) 
