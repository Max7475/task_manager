from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import sessionLocal, engine, Base
from routers import user, auth, task, taskcomment, priority, status
import models

# Initialisation des tables dans la base
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Configuration CORS
origins = [
    "http://localhost:5173",  # Frontend React local
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # Autorise seulement le frontend React
    allow_credentials=True,
    allow_methods=["*"],          # Autorise toutes les méthodes HTTP (GET, POST, etc.)
    allow_headers=["*"],          # Autorise tous les headers (ex: Authorization)
)

# Inclusion des routers
app.include_router(user.router)
app.include_router(task.router)
app.include_router(taskcomment.router)
app.include_router(priority.router)
app.include_router(status.router)
app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "FastAPI est connecté à PostgreSQL"}
