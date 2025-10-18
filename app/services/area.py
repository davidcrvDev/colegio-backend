# app/services/area.py
from sqlalchemy.orm import Session
from app.models.base import Area as AreaModel
from app.schemas.area import AreaCreate

# -------------------------
# CREATE
# -------------------------
def create_area(db: Session, area: AreaCreate) -> AreaModel:
    db_area = AreaModel(nombre=area.nombre)
    db.add(db_area)
    db.commit()
    db.refresh(db_area)
    return db_area

# -------------------------
# READ
# -------------------------
def get_area(db: Session, area_id: int) -> AreaModel | None:
    return db.query(AreaModel).filter(AreaModel.id_area == area_id).first()

def get_areas(db: Session, skip: int = 0, limit: int = 100) -> list[AreaModel]:
    return db.query(AreaModel).offset(skip).limit(limit).all()

def get_area_by_name(db: Session, nombre: str) -> AreaModel | None:
    return db.query(AreaModel).filter(AreaModel.nombre == nombre).first()

# -------------------------
# UPDATE
# -------------------------
def update_area(db: Session, area_id: int, area: AreaCreate) -> AreaModel | None:
    db_area = get_area(db, area_id)
    if not db_area:
        return None
    db_area.nombre = area.nombre
    db.commit()
    db.refresh(db_area)
    return db_area

# -------------------------
# DELETE
# -------------------------
def delete_area(db: Session, area_id: int) -> bool:
    db_area = get_area(db, area_id)
    if not db_area:
        return False
    db.delete(db_area)
    db.commit()
    return True
