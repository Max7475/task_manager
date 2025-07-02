from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()  # Charge les variables du fichier .env

DATABASE_URL= os.getenv("DATABASE_URL")

# Crée l'engine (connexion à PostgreSQL)
engine = create_engine(DATABASE_URL)

# Création de la session
sessionLocal= sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base pour les modèles ORM
Base=declarative_base()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()