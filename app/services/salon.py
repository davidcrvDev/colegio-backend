from sqlalchemy.orm import Session
from app.models.base import Salon as SalonModel
from app.schemas.salon import SalonCreate

def get_salon_by_codigo(db: Session, codigo: str):
    return db.query(SalonModel).filter(SalonModel.codigo == codigo).first()

def get_salon(db: Session, salon_id: int):
    return db.query(SalonModel).filter(SalonModel.id_salon == salon_id).first()

def get_salones(db: Session, skip: int = 0, limit: int = 100):
    return db.query(SalonModel).offset(skip).limit(limit).all()

def create_salon(db: Session, salon: SalonCreate):
    db_salon = SalonModel(**salon.model_dump())
    db.add(db_salon)
    db.commit()
    db.refresh(db_salon)
    return db_salon

def update_salon(db: Session, salon_id: int, salon: SalonCreate):
    db_salon = get_salon(db, salon_id)
    if db_salon:
        for key, value in salon.model_dump(exclude_unset=True).items():
            setattr(db_salon, key, value)
        db.commit()
        db.refresh(db_salon)
    return db_salon

def delete_salon(db: Session, salon_id: int):
    db_salon = get_salon(db, salon_id)
    if db_salon:
        db.delete(db_salon)
        db.commit()
    return db_salon