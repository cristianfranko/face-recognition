import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Leer la URL de la base de datos desde las variables de entorno.
DATABASE_URL = os.getenv("DATABASE_URL")

# 2. Modificar el "engine" para PostgreSQL.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def init_db():
    from app import models
    # Esto creará la tabla 'persons' en la base de datos de Supabase si no existe.
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()