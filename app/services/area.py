from sqlalchemy.orm import Session
from app.models.base import Area as AreaModel
from app.schemas.area import AreaCreate

# C = Create
def create_area(db: Session, area: AreaCreate):
    db_area = AreaModel(nombre=area.nombre)
    db.add(db_area)
    db.commit()
    db.refresh(db_area)
    return db_area

# R = Read
def get_area(db: Session, area_id: int):
    return db.query(AreaModel).filter(AreaModel.id_area == area_id).first()

def get_areas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(AreaModel).offset(skip).limit(limit).all()

def get_area_by_name(db: Session, nombre: str):
    return db.query(AreaModel).filter(AreaModel.nombre == nombre).first()

# U = Update
def update_area(db: Session, area_id: int, area: AreaCreate):
    db_area = get_area(db, area_id)
    if db_area:
        db_area.nombre = area.nombre
        db.commit()
        db.refresh(db_area)
    return db_area

# D = Delete
def delete_area(db: Session, area_id: int):
    db_area = get_area(db, area_id)
    if db_area:
        db.delete(db_area)
        db.commit()
    return db_area