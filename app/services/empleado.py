from sqlalchemy.orm import Session
from app.models.base import Empleado as EmpleadoModel
from app.schemas.empleado import EmpleadoCreate

def get_empleado(db: Session, empleado_id: str):
    return db.query(EmpleadoModel).filter(EmpleadoModel.id_empleado == empleado_id).first()

def get_empleados(db: Session, skip: int = 0, limit: int = 100):
    return db.query(EmpleadoModel).offset(skip).limit(limit).all()

def create_empleado(db: Session, empleado: EmpleadoCreate):
    db_empleado = EmpleadoModel(**empleado.model_dump())
    db.add(db_empleado)
    db.commit()
    db.refresh(db_empleado)
    return db_empleado

def update_empleado(db: Session, empleado_id: str, empleado: EmpleadoCreate):
    db_empleado = get_empleado(db, empleado_id)
    if db_empleado:
        for key, value in empleado.model_dump(exclude_unset=True).items():
            setattr(db_empleado, key, value)
        db.commit()
        db.refresh(db_empleado)
    return db_empleado

def delete_empleado(db: Session, empleado_id: str):
    db_empleado = get_empleado(db, empleado_id)
    if db_empleado:
        db.delete(db_empleado)
        db.commit()
    return db_empleado