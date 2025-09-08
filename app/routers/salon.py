from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.salon import Salon as SalonSchema, SalonCreate
from app.services import salon as salon_service

router = APIRouter(
    prefix="/salones",
    tags=["Salones"],
)

@router.post("/", response_model=SalonSchema)
def create_salon_route(salon: SalonCreate, db: Session = Depends(get_db)):
    db_salon = salon_service.get_salon_by_codigo(db, codigo=salon.codigo)
    if db_salon:
        raise HTTPException(status_code=400, detail="El salón ya existe.")
    return salon_service.create_salon(db=db, salon=salon)

@router.get("/{salon_id}", response_model=SalonSchema)
def read_salon_route(salon_id: int, db: Session = Depends(get_db)):
    db_salon = salon_service.get_salon(db, salon_id=salon_id)
    if db_salon is None:
        raise HTTPException(status_code=404, detail="Salón no encontrado.")
    return db_salon

@router.get("/", response_model=list[SalonSchema])
def read_salones_route(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return salon_service.get_salones(db, skip=skip, limit=limit)

@router.put("/{salon_id}", response_model=SalonSchema)
def update_salon_route(salon_id: int, salon: SalonCreate, db: Session = Depends(get_db)):
    db_salon = salon_service.update_salon(db, salon_id=salon_id, salon=salon)
    if db_salon is None:
        raise HTTPException(status_code=404, detail="Salón no encontrado.")
    return db_salon

@router.delete("/{salon_id}")
def delete_salon_route(salon_id: int, db: Session = Depends(get_db)):
    db_salon = salon_service.delete_salon(db, salon_id=salon_id)
    if db_salon is None:
        raise HTTPException(status_code=404, detail="Salón no encontrado.")
    return {"message": "Salón eliminado correctamente."}