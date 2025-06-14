from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from routers.auth import get_current_user


router = APIRouter(prefix="/taskcomment", tags=["TaskComment"])

@router.post("/", response_model=schemas.TaskCommentRead)
def create_taskcomment(
    taskcomment: schemas.TaskCommentCreate,  # ce schéma n'inclut PAS user_id
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)  # utilisateur extrait du token
):
    task = db.query(models.Task).filter(models.Task.id == taskcomment.task_id).first()
    if not task:
        raise HTTPException(status_code=400, detail="Tâche non trouvée")

    new_taskcomment = models.TaskComment(
        content=taskcomment.content,
        task_id=taskcomment.task_id,
        user_id=current_user.id  # <- ici, on injecte automatiquement le user_id
    )

    db.add(new_taskcomment)
    db.commit()
    db.refresh(new_taskcomment)
    return new_taskcomment


@router.get("/", response_model=list[schemas.TaskCommentRead])
def read_alltaskcomment(db: Session = Depends(get_db)):
    return db.query(models.TaskComment).all()

@router.get("/{taskcomment_id}", response_model=schemas.TaskCommentRead)
def read_taskcomment(taskcomment_id: int, db: Session = Depends(get_db)):
    taskcomment = db.query(models.TaskComment).filter(models.TaskComment.id == taskcomment_id).first()
    if not taskcomment: 
        raise HTTPException(status_code=404, detail="Commentaire non trouvé")
    return taskcomment

@router.put("/{taskcomment_id}", response_model=schemas.TaskCommentRead)
def update_taskcomment(taskcomment_id: int, taskcomment_update: schemas.TaskCommentUpdate, db : Session = Depends(get_db)):
    taskcomment = db.query(models.TaskComment).filter(models.TaskComment.id == taskcomment_id).first()
    if not taskcomment:
        raise HTTPException(status_code=404, detail="Commentaire non trouvé")
    for key, value in taskcomment_update.dict(exclude_unset=True).items():
        setattr(taskcomment, key, value)

        db.commit()
        db.refresh(taskcomment)
        return taskcomment
    
@router.delete("/{taskcomment_id}")
def delete_taskcomment(taskcomment_id: int, db: Session = Depends(get_db)):
    taskcomment = db.query(models.TaskComment).filter(models.TaskComment.id == taskcomment_id).first()
    if not taskcomment:
        raise HTTPException(status_code=404, detail="commentaire non trouvé")
    db.delete(taskcomment)
    db.commit()
    return{"message": "Commentaire supprimé avec succès"}


    