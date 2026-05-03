import os
from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://devuser:devpass@localhost:5432/inspectionsdb")
engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()
metadata = Base.metadata

def init_db():
    # Create tables if not exist (for dev). For production use Alembic migrations.
    from . import models
    metadata.create_all(bind=engine)
