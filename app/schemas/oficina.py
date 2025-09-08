from pydantic import BaseModel
from typing import Optional

class OficinaBase(BaseModel):
    codigo: str
    nombre: str
    id_area: int

class OficinaCreate(OficinaBase):
    pass

class Oficina(OficinaBase):
    id_oficina: int
    
    class Config:
        from_attributes = True