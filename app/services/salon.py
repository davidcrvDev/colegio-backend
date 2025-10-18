# app/services/salon.py
from sqlalchemy.orm import Session
from app.models.base import Salon as SalonModel
from app.schemas.salon import SalonCreate

# -------------------------
# READ
# -------------------------
def get_salon(db: Session, salon_id: int) -> SalonModel | None:
    return db.query(SalonModel).filter(SalonModel.id_salon == salon_id).first()

def get_salon_by_codigo(db: Session, codigo: str) -> SalonModel | None:
    return db.query(SalonModel).filter(SalonModel.codigo == codigo).first()

def get_salones(db: Session, skip: int = 0, limit: int = 100) -> list[SalonModel]:
    return db.query(SalonModel).offset(skip).limit(limit).all()

# -------------------------
# CREATE
# -------------------------
def create_salon(db: Session, salon: SalonCreate) -> SalonModel:
    db_salon = SalonModel(**salon.model_dump())
    db.add(db_salon)
    db.commit()
    db.refresh(db_salon)
    return db_salon

# -------------------------
# UPDATE
# -------------------------
def update_salon(db: Session, salon_id: int, salon: SalonCreate) -> SalonModel | None:
    db_salon = get_salon(db, salon_id)
    if not db_salon:
        return None
    for key, value in salon.model_dump(exclude_unset=True).items():
        setattr(db_salon, key, value)
    db.commit()
    db.refresh(db_salon)
    return db_salon

# -------------------------
# DELETE
# -------------------------
def delete_salon(db: Session, salon_id: int) -> bool:
    db_salon = get_salon(db, salon_id)
    if not db_salon:
        return False
    db.delete(db_salon)
    db.commit()
    return True
