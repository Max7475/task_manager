from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import sessionLocal, engine, Base
from routers import user,auth, task, taskcomment, priority, status
import models

# Initialisation des tables dans la base
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(task.router)
app.include_router(taskcomment.router)
app.include_router(priority.router)
app.include_router(status.router)
app.include_router(auth.router)

@app.get("/")
def read_root():
    return{"message": "FastAPI est connecté à PostgreSQL"}
