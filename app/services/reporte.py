# app/services/reporte.py

from sqlalchemy.orm import Session, joinedload
from typing import List
from app.models.base import Area as AreaModel, Oficina as OficinaModel # Asegúrate de importar OficinaModel

def get_reporte_areas_y_empleados(db: Session) -> List[AreaModel]:
    return db.query(AreaModel).options(
        joinedload(AreaModel.oficinas).joinedload(OficinaModel.empleados) # Corrección aquí
    ).all()