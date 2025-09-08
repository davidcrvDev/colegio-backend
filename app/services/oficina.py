from sqlalchemy.orm import Session
from app.models.base import Oficina as OficinaModel
from app.schemas.oficina import OficinaCreate

def get_oficina_by_codigo(db: Session, codigo: str):
    return db.query(OficinaModel).filter(OficinaModel.codigo == codigo).first()

def get_oficina(db: Session, oficina_id: int):
    return db.query(OficinaModel).filter(OficinaModel.id_oficina == oficina_id).first()

def get_oficinas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(OficinaModel).offset(skip).limit(limit).all()

def create_oficina(db: Session, oficina: OficinaCreate):
    db_oficina = OficinaModel(codigo=oficina.codigo, nombre=oficina.nombre, id_area=oficina.id_area)
    db.add(db_oficina)
    db.commit()
    db.refresh(db_oficina)
    return db_oficina

def update_oficina(db: Session, oficina_id: int, oficina: OficinaCreate):
    db_oficina = get_oficina(db, oficina_id)
    if db_oficina:
        db_oficina.codigo = oficina.codigo
        db_oficina.nombre = oficina.nombre
        db_oficina.id_area = oficina.id_area
        db.commit()
        db.refresh(db_oficina)
    return db_oficina

def delete_oficina(db: Session, oficina_id: int):
    db_oficina = get_oficina(db, oficina_id)
    if db_oficina:
        db.delete(db_oficina)
        db.commit()
    return db_oficina