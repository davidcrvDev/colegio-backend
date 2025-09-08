from fastapi import APIRouter, Depends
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
    reporte_data = reporte_service.get_reporte_areas_y_empleados(db)
    return reporte_data