from pydantic import BaseModel
from typing import Optional

class SalonBase(BaseModel):
    codigo: str
    capacidad: Optional[int] = None
    descripcion: Optional[str] = None

class SalonCreate(SalonBase):
    pass

class Salon(SalonBase):
    id_salon: int

    class Config:
        from_attributes = True