from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from routers.auth import get_current_user

router = APIRouter(prefix="/priorities", tags=["Priority"])

@router.post("/", response_model=schemas.PriorityRead)
def create_priority(priority: schemas.PriorityCreate, db: Session = Depends(get_db)):
    db_priority = db.query(models.Priority).filter(models.Priority.name == priority.name).first()
    if db_priority:
        raise HTTPException(status_code=400, detail="Cette priorité existe déjà.")
    
    # On ignore task_id ici si la priorité n'est pas liée à une tâche spécifique
    new_priority = models.Priority(name=priority.name)
    db.add(new_priority)
    db.commit()
    db.refresh(new_priority)
    return new_priority


@router.get("/", response_model=list[schemas.PriorityRead])
def get_priorities(db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user)):
    return db.query(models.Priority).all()


@router.get("/{priority_id}", response_model=schemas.PriorityRead)
def get_priority(priority_id: int, db: Session = Depends(get_db)):
    priority = db.query(models.Priority).filter(models.Priority.id == priority_id).first()
    if not priority:
        raise HTTPException(status_code=404, detail="Priorité non trouvée")
    return priority


@router.put("/{priority_id}", response_model=schemas.PriorityRead)
def update_priority(priority_id: int, priority_update: schemas.PriorityUpdate, db: Session = Depends(get_db)):
    priority = db.query(models.Priority).filter(models.Priority.id == priority_id).first()
    if not priority:
        raise HTTPException(status_code=404, detail="Priorité non trouvée")

    for key, value in priority_update.dict(exclude_unset=True).items():
        setattr(priority, key, value)
    
    db.commit()
    db.refresh(priority)
    return priority


@router.delete("/{priority_id}")
def delete_priority(priority_id: int, db: Session = Depends(get_db)):
    priority = db.query(models.Priority).filter(models.Priority.id == priority_id).first()
    if not priority:
        raise HTTPException(status_code=404, detail="Priorité non trouvée")

    db.delete(priority)
    db.commit()
    return {"message": "Priorité supprimée avec succès"}
