from pydantic import BaseModel

class AreaBase(BaseModel):
    nombre: str

class AreaCreate(AreaBase):
    pass

class Area(AreaBase):
    id_area: int

    class Config:
        from_attributes = True