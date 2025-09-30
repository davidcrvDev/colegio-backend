# app/services/empleado.py
from sqlalchemy.orm import Session
from app.models.base import Empleado as EmpleadoModel
from app.schemas.empleado import EmpleadoCreate

# -------------------------
# READ
# -------------------------
def get_empleado(db: Session, empleado_id: int) -> EmpleadoModel | None:
    return db.query(EmpleadoModel).filter(EmpleadoModel.id_empleado == empleado_id).first()

def get_empleados(db: Session, skip: int = 0, limit: int = 100) -> list[EmpleadoModel]:
    return db.query(EmpleadoModel).offset(skip).limit(limit).all()

# -------------------------
# CREATE
# -------------------------
def create_empleado(db: Session, empleado: EmpleadoCreate) -> EmpleadoModel:
    db_empleado = EmpleadoModel(**empleado.model_dump())
    db.add(db_empleado)
    db.commit()
    db.refresh(db_empleado)
    return db_empleado

# -------------------------
# UPDATE
# -------------------------
def update_empleado(db: Session, empleado_id: int, empleado: EmpleadoCreate) -> EmpleadoModel | None:
    db_empleado = get_empleado(db, empleado_id)
    if not db_empleado:
        return None
    for key, value in empleado.model_dump(exclude_unset=True).items():
        setattr(db_empleado, key, value)
    db.commit()
    db.refresh(db_empleado)
    return db_empleado

# -------------------------
# DELETE
# -------------------------
def delete_empleado(db: Session, empleado_id: int) -> bool:
    db_empleado = get_empleado(db, empleado_id)
    if not db_empleado:
        return False
    db.delete(db_empleado)
    db.commit()
    return True
