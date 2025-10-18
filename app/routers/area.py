# app/routers/area.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.area import Area as AreaSchema, AreaCreate
from app.services import area as area_service

router = APIRouter(
    prefix="/areas",
    tags=["Áreas"],
)

# Crear área
@router.post("/", response_model=AreaSchema)
def create_area_route(area: AreaCreate, db: Session = Depends(get_db)):
    db_area = area_service.get_area_by_name(db, nombre=area.nombre)
    if db_area:
        raise HTTPException(status_code=400, detail="El área ya existe.")
    return area_service.create_area(db=db, area=area)

# Leer área por ID
@router.get("/{area_id}", response_model=AreaSchema)
def read_area_route(area_id: int, db: Session = Depends(get_db)):
    db_area = area_service.get_area(db, area_id=area_id)
    if not db_area:
        raise HTTPException(status_code=404, detail="Área no encontrada.")
    return db_area

# Leer todas las áreas
@router.get("/", response_model=List[AreaSchema])
def read_areas_route(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return area_service.get_areas(db, skip=skip, limit=limit)

# Actualizar área
@router.put("/{area_id}", response_model=AreaSchema)
def update_area_route(area_id: int, area: AreaCreate, db: Session = Depends(get_db)):
    db_area = area_service.update_area(db, area_id=area_id, area=area)
    if not db_area:
        raise HTTPException(status_code=404, detail="Área no encontrada.")
    return db_area

# Eliminar área
@router.delete("/{area_id}")
def delete_area_route(area_id: int, db: Session = Depends(get_db)):
    db_area = area_service.delete_area(db, area_id=area_id)
    if not db_area:
        raise HTTPException(status_code=404, detail="Área no encontrada.")
    return {"message": "Área eliminada correctamente."}
