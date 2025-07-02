from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from database import get_db
import models, schemas
from routers.auth import get_current_user
from typing import List

router = APIRouter(prefix="/taskcomments", tags=["TaskComment"])

@router.post("/", response_model=schemas.TaskCommentRead)
def create_taskcomment(
    taskcomment: schemas.TaskCommentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    task = db.query(models.Task).filter(models.Task.id == taskcomment.task_id).first()
    if not task:
        raise HTTPException(status_code=400, detail="Tâche non trouvée")
    
    new_taskcomment = models.TaskComment(
        content=taskcomment.content,
        task_id=taskcomment.task_id,
        user_id=current_user.id
    )
    db.add(new_taskcomment)
    db.commit()
    db.refresh(new_taskcomment)
    
    # 🔧 SOLUTION : Construire manuellement la réponse avec le prénom
    return schemas.TaskCommentRead(
        id=new_taskcomment.id,
        content=new_taskcomment.content,
        user_Prenom=current_user.Prenom,  # ← Utilise le prénom de current_user
        task_id=new_taskcomment.task_id,
        created_at=new_taskcomment.created_at
    )
# ✅ Lire tous les commentaires
@router.get("/", response_model=list[schemas.TaskCommentRead])
def read_alltaskcomment(db: Session = Depends(get_db)):
    comments = db.query(models.TaskComment)\
                 .options(joinedload(models.TaskComment.user))\
                 .all()
    
    result = []
    for comment in comments:
        result.append(
            schemas.TaskCommentRead(
                id=comment.id,
                content=comment.content,
                user_Prenom=comment.user.Prenom,
                task_id=comment.task_id,
                created_at=comment.created_at
            )
        )
    
    return result
# ✅ Lire un seul commentaire
@router.get("/{taskcomment_id}", response_model=schemas.TaskCommentRead)
def read_taskcomment(taskcomment_id: int, db: Session = Depends(get_db)):
    taskcomment = db.query(models.TaskComment)\
                    .options(joinedload(models.TaskComment.user))\
                    .filter(models.TaskComment.id == taskcomment_id)\
                    .first()
    if not taskcomment:
        raise HTTPException(status_code=404, detail="Commentaire non trouvé")
    
    return schemas.TaskCommentRead(
        id=taskcomment.id,
        content=taskcomment.content,
        user_Prenom=taskcomment.user.Prenom,
        task_id=taskcomment.task_id,
        created_at=taskcomment.created_at
    )

@router.get("/taskcomments/task/{task_id}", response_model=List[schemas.TaskCommentRead])
def read_taskcomments_by_task(task_id: int, db: Session = Depends(get_db)):
    comments = db.query(models.TaskComment)\
                 .options(joinedload(models.TaskComment.user))\
                 .filter(models.TaskComment.task_id == task_id)\
                 .all()
    
    result = []
    for comment in comments:
        result.append(
            schemas.TaskCommentRead(
                id=comment.id,
                content=comment.content,
                user_Prenom=comment.user.Prenom,
                task_id=comment.task_id,
                created_at=comment.created_at
            )
        )
    
    return result
# 🔐 Modifier un commentaire (seulement l’auteur)
@router.put("/{taskcomment_id}", response_model=schemas.TaskCommentRead)
def update_taskcomment(
    taskcomment_id: int,
    taskcomment_update: schemas.TaskCommentUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    taskcomment = db.query(models.TaskComment).filter(models.TaskComment.id == taskcomment_id).first()
    if not taskcomment:
        raise HTTPException(status_code=404, detail="Commentaire non trouvé")
    if taskcomment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Non autorisé à modifier ce commentaire")

    for key, value in taskcomment_update.dict(exclude_unset=True).items():
        setattr(taskcomment, key, value)

    db.commit()
    db.refresh(taskcomment)
    return taskcomment

# 🔐 Supprimer un commentaire (seulement l’auteur)
@router.delete("/{taskcomment_id}")
def delete_taskcomment(
    taskcomment_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    taskcomment = db.query(models.TaskComment).filter(models.TaskComment.id == taskcomment_id).first()
    if not taskcomment:
        raise HTTPException(status_code=404, detail="Commentaire non trouvé")
    if taskcomment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Non autorisé à supprimer ce commentaire")

    db.delete(taskcomment)
    db.commit()
    return {"message": "Commentaire supprimé avec succès"}
