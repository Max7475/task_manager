from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db 
import models, schemas
from routers.auth import get_current_user
from datetime import datetime

router = APIRouter(prefix="/tasks", tags=["Task"])

@router.post("/", response_model=schemas.TaskRead)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    # Vérifier si une tâche avec le même titre existe déjà
    db_task = db.query(models.Task).filter(models.Task.title == task.title).first()
    if db_task:
        raise HTTPException(status_code=400, detail="Tâche déjà existante")
    
    # Convertir les données en dictionnaire et traiter les valeurs 0
    task_data = task.dict()
    # Convertir 0 en None pour les clés étrangères optionnelles
    if task_data.get('priority_id') == 0:
        task_data['priority_id'] = None
    
    if task_data.get('status_id') == 0:
        task_data['status_id'] = None
    
    # Ajouter l'ID du propriétaire
    task_data['owner_id'] = current_user.id
    
    # Créer la nouvelle tâche
    new_task = models.Task(**task_data)
    
    try:
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        return new_task
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création: {str(e)}")

@router.get("/", response_model=list[schemas.TaskRead])
def read_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).all()

@router.get("/{task_id}", response_model=schemas.TaskRead)
def read_task(task_id: int, db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Tâche non trouvée")
    return task

@router.put("/{task_id}", response_model=schemas.TaskRead)
def update_task(task_id: int, task_update: schemas.TaskUpdate, db: Session =  Depends(get_db), current_user: models.User = Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Tâche non trouvée")
    
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Non autorisé à modifier cette tâche")
    
    for key, value in task_update.dict(exclude_unset=True).items():
        # Si la clé est priority_id ou status_id et que la valeur est 0, on la remplace par None
        if key in ("priority_id", "status_id") and value == 0:
            setattr(task, key, None)
        else:
            setattr(task, key, value)

    task.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(task)
    return task

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session =  Depends(get_db), current_user: models.User = Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Tâche non trouvée")
    
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Non autorisé à supprimer cette tâche")
    db.delete(task)
    db.commit()
    return {"message": "Tâche supprimée"}
