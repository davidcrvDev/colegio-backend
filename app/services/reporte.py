# app/services/reporte.py

from sqlalchemy.orm import Session, joinedload
from typing import List
from app.models.base import Area as AreaModel, Oficina as OficinaModel, Empleado as EmpleadoModel


def get_reporte_areas_y_empleados(db: Session) -> List[AreaModel]:
    """
    Devuelve todas las áreas con sus oficinas y empleados relacionados.
    Optimizado con joinedload para evitar consultas N+1.
    """
    return (
        db.query(AreaModel)
        .options(
            joinedload(AreaModel.oficinas).joinedload(OficinaModel.empleados)
        )
        .all()
    )
