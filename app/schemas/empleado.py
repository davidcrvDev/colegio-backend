from pydantic import BaseModel, Field
from typing import Optional

class EmpleadoBase(BaseModel):
    id_empleado: str
    nombre: str
    tipo_empleado: str = Field(..., description="Opciones: 'administrativo', 'profesor'")
    tipo_profesor: Optional[str] = Field(None, description="Opciones: 'planta', 'contratista', o nulo")
    id_oficina: int

class EmpleadoCreate(EmpleadoBase):
    pass

class Empleado(EmpleadoBase):
    
    class Config:
        from_attributes = True