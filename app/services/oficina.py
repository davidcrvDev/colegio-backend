# app/services/oficina.py
from sqlalchemy.orm import Session
from app.models.base import Oficina as OficinaModel
from app.schemas.oficina import OficinaCreate

# -------------------------
# READ
# -------------------------
def get_oficina(db: Session, oficina_id: int) -> OficinaModel | None:
    return db.query(OficinaModel).filter(OficinaModel.id_oficina == oficina_id).first()

def get_oficina_by_codigo(db: Session, codigo: str) -> OficinaModel | None:
    return db.query(OficinaModel).filter(OficinaModel.codigo == codigo).first()

def get_oficinas(db: Session, skip: int = 0, limit: int = 100) -> list[OficinaModel]:
    return db.query(OficinaModel).offset(skip).limit(limit).all()

# -------------------------
# CREATE
# -------------------------
def create_oficina(db: Session, oficina: OficinaCreate) -> OficinaModel:
    db_oficina = OficinaModel(**oficina.model_dump())
    db.add(db_oficina)
    db.commit()
    db.refresh(db_oficina)
    return db_oficina

# -------------------------
# UPDATE
# -------------------------
def update_oficina(db: Session, oficina_id: int, oficina: OficinaCreate) -> OficinaModel | None:
    db_oficina = get_oficina(db, oficina_id)
    if not db_oficina:
        return None
    for key, value in oficina.model_dump(exclude_unset=True).items():
        setattr(db_oficina, key, value)
    db.commit()
    db.refresh(db_oficina)
    return db_oficina

# -------------------------
# DELETE
# -------------------------
def delete_oficina(db: Session, oficina_id: int) -> bool:
    db_oficina = get_oficina(db, oficina_id)
    if not db_oficina:
        return False
    db.delete(db_oficina)
    db.commit()
    return True
