from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from routers.auth import get_current_user


router = APIRouter(prefix="/status", tags=["Status"])

@router.post("/", response_model=schemas.StatusRead)
def create_status(status: schemas.StatusCreate, db:Session = Depends(get_db)):
    db_status =  db.query(models.Status).filter(models.Status.name == status.name).first()
    if db_status:
        raise HTTPException(status_code=400, detail="Ce status existe déjà")
    new_status = models.Status(**status.dict())
    db.add(new_status)
    db.commit()
    db.refresh(new_status)
    return new_status

@router.get("/", response_model=list[schemas.StatusRead])
def get_statuses(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Status).all()

@router.get("/{status_id}", response_model=schemas.StatusRead)
def get_status(status_id: int, db : Session = Depends(get_db)):
    status = db.query(models.Status).filter(models.Status.id == status_id).first()
    if not status:
        raise HTTPException(status_code=404, detail="Status non trouvé")
    return status


@router.put("/{status_id}", response_model=schemas.StatusRead)
def update_status(status_id: int, status_update: schemas.StatusUpdate, db: Session = Depends(get_db)):
    status = db.query(models.Status).filter(models.Status.id == status_id).first()
    if not status:
        raise HTTPException(status_code=404, detail="Status non trouvé")
    for key, value in status_update.dict(exclude_unset=True).items():
        setattr(status, key, value)
    db.commit()
    db.refresh(status)
    return status

@router.delete("/{status_id}")
def delete_status(status_id: int, db : Session = Depends(get_db)):
    status = db.query(models.Status).filter(models.Status.id == status_id).first()
    if not status:
        raise HTTPException(status_code=404, detail="Status non trouvé")
    db.delete(status)
    db.commit()
    return{"message": "Status supprimée avec succès"}