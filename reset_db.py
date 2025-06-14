from sqlalchemy import create_engine
from models import Base  # Là où se trouvent tes modèles (Task, TaskComment, etc.)
from database import engine  # Ton engine SQLAlchemy avec la bonne URL vers PostgreSQL

def reset_database():
    print("Suppression des tables existantes...")
    Base.metadata.drop_all(bind=engine)

    print("Création des tables...")
    Base.metadata.create_all(bind=engine)

    print("✅ Base de données réinitialisée avec succès.")

if __name__ == "__main__":
    reset_database()
