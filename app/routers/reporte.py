from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.reporte import AreaConOficinasYEmpleados
from app.services import reporte as reporte_service

router = APIRouter(
    prefix="/reportes",
    tags=["Reportes"],
)

@router.get("/areas-empleados", response_model=List[AreaConOficinasYEmpleados])
def generar_reporte_areas_y_empleados(db: Session = Depends(get_db)):
    """
    Genera un reporte con las áreas, sus oficinas y empleados.
    """
    reporte_data = reporte_service.get_reporte_areas_y_empleados(db)

    if not reporte_data:
        raise HTTPException(status_code=404, detail="No se encontraron datos para el reporte.")

    return reporte_data
