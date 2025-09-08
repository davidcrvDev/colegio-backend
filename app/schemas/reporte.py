# app/schemas/reporte.py

from pydantic import BaseModel
from typing import List, Optional

# Esquema para un Empleado en el contexto del reporte
class EmpleadoSchema(BaseModel):
    id_empleado: str
    nombre: str
    tipo_empleado: str
    tipo_profesor: Optional[str] = None
    id_oficina: int

    class Config:
        orm_mode = True
        
# Esquema para una Oficina que incluye sus Empleados
class OficinaConEmpleados(BaseModel):
    id_oficina: int
    codigo: str
    nombre: str
    id_area: int
    empleados: List[EmpleadoSchema] = []

    class Config:
        orm_mode = True

# Esquema principal para un Área que incluye sus Oficinas y Empleados
class AreaConOficinasYEmpleados(BaseModel):
    id_area: int
    nombre: str
    oficinas: List[OficinaConEmpleados] = []

    class Config:
        orm_mode = True