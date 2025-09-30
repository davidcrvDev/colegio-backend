# app/routers/oficina.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.oficina import Oficina as OficinaSchema, OficinaCreate
from app.services import oficina as oficina_service

router = APIRouter(
    prefix="/oficinas",
    tags=["Oficinas"],
)

# Crear oficina
@router.post("/", response_model=OficinaSchema)
def create_oficina_route(oficina: OficinaCreate, db: Session = Depends(get_db)):
    db_oficina = oficina_service.get_oficina_by_codigo(db, codigo=oficina.codigo)
    if db_oficina:
        raise HTTPException(status_code=400, detail="La oficina ya existe.")
    return oficina_service.create_oficina(db=db, oficina=oficina)

# Leer oficina por ID
@router.get("/{oficina_id}", response_model=OficinaSchema)
def read_oficina_route(oficina_id: int, db: Session = Depends(get_db)):
    db_oficina = oficina_service.get_oficina(db, oficina_id=oficina_id)
    if not db_oficina:
        raise HTTPException(status_code=404, detail="Oficina no encontrada.")
    return db_oficina

# Leer todas las oficinas
@router.get("/", response_model=List[OficinaSchema])
def read_oficinas_route(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return oficina_service.get_oficinas(db, skip=skip, limit=limit)

# Actualizar oficina
@router.put("/{oficina_id}", response_model=OficinaSchema)
def update_oficina_route(oficina_id: int, oficina: OficinaCreate, db: Session = Depends(get_db)):
    db_oficina = oficina_service.update_oficina(db, oficina_id=oficina_id, oficina=oficina)
    if not db_oficina:
        raise HTTPException(status_code=404, detail="Oficina no encontrada.")
    return db_oficina

# Eliminar oficina
@router.delete("/{oficina_id}")
def delete_oficina_route(oficina_id: int, db: Session = Depends(get_db)):
    db_oficina = oficina_service.delete_oficina(db, oficina_id=oficina_id)
    if not db_oficina:
        raise HTTPException(status_code=404, detail="Oficina no encontrada.")
    return {"message": "Oficina eliminada correctamente."}
