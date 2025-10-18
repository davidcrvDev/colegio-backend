# app/routers/empleado.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.empleado import Empleado as EmpleadoSchema, EmpleadoCreate
from app.services import empleado as empleado_service

router = APIRouter(
    prefix="/empleados",
    tags=["Empleados"],
)

# Crear empleado
@router.post("/", response_model=EmpleadoSchema)
def create_empleado_route(empleado: EmpleadoCreate, db: Session = Depends(get_db)):
    db_empleado = empleado_service.get_empleado(db, empleado_id=empleado.id_empleado)
    if db_empleado:
        raise HTTPException(status_code=400, detail="El empleado ya existe.")
    return empleado_service.create_empleado(db=db, empleado=empleado)

# Leer empleado por ID
@router.get("/{empleado_id}", response_model=EmpleadoSchema)
def read_empleado_route(empleado_id: str, db: Session = Depends(get_db)):
    db_empleado = empleado_service.get_empleado(db, empleado_id=empleado_id)
    if not db_empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado.")
    return db_empleado

# Leer todos los empleados
@router.get("/", response_model=List[EmpleadoSchema])
def read_empleados_route(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return empleado_service.get_empleados(db, skip=skip, limit=limit)

# Actualizar empleado
@router.put("/{empleado_id}", response_model=EmpleadoSchema)
def update_empleado_route(empleado_id: str, empleado: EmpleadoCreate, db: Session = Depends(get_db)):
    db_empleado = empleado_service.update_empleado(db, empleado_id=empleado_id, empleado=empleado)
    if not db_empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado.")
    return db_empleado

# Eliminar empleado
@router.delete("/{empleado_id}")
def delete_empleado_route(empleado_id: str, db: Session = Depends(get_db)):
    db_empleado = empleado_service.delete_empleado(db, empleado_id=empleado_id)
    if not db_empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado.")
    return {"message": "Empleado eliminado correctamente."}
