import strawberry
from typing import List, Optional
from strawberry.fastapi import GraphQLRouter
from sqlalchemy.orm import Session, joinedload
from app.database import SessionLocal
from app.models.base import Area, Salon, Oficina, Empleado

# Dependency para la sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------
# Definición de Tipos GraphQL
# -------------------------
@strawberry.type
class AreaType:
    id_area: int
    nombre: str

    idArea: int = strawberry.field(name="idArea", resolver=lambda self: self.id_area)  # Alias para camelCase

    @strawberry.field
    def oficinas(self, info) -> List["OficinaType"]:
        return info.context["db"].query(Oficina).filter(Oficina.id_area == self.id_area).all()

    @classmethod
    def from_model(cls, model: Area) -> "AreaType":
        return cls(id_area=model.id_area, nombre=model.nombre)

@strawberry.type
class SalonType:
    id_salon: int
    codigo: str
    capacidad: int
    descripcion: str

    idSalon: int = strawberry.field(name="idSalon", resolver=lambda self: self.id_salon)  # Alias para camelCase

    @classmethod
    def from_model(cls, model: Salon) -> "SalonType":
        return cls(id_salon=model.id_salon, codigo=model.codigo, capacidad=model.capacidad, descripcion=model.descripcion)

@strawberry.type
class OficinaType:
    id_oficina: int
    codigo: str
    nombre: str
    id_area: int

    idOficina: int = strawberry.field(name="idOficina", resolver=lambda self: self.id_oficina)  # Alias para camelCase
    idArea: int = strawberry.field(name="idArea", resolver=lambda self: self.id_area)  # Alias para camelCase

    @strawberry.field
    def area(self, info) -> Optional["AreaType"]:
        return info.context["db"].query(Area).options(joinedload(Area.oficinas)).filter(Area.id_area == self.id_area).first()

    @strawberry.field
    def empleados(self, info) -> List["EmpleadoType"]:
        return info.context["db"].query(Empleado).filter(Empleado.id_oficina == self.id_oficina).all()

    @classmethod
    def from_model(cls, model: Oficina) -> "OficinaType":
        return cls(id_oficina=model.id_oficina, codigo=model.codigo, nombre=model.nombre, id_area=model.id_area)

@strawberry.type
class EmpleadoType:
    id_empleado: str  # Cambiado a str para coincidir con base.py
    nombre: str
    tipo_empleado: str
    tipo_profesor: Optional[str]
    id_oficina: int  # FK como escalar, no lista

    idEmpleado: str = strawberry.field(name="idEmpleado", resolver=lambda self: self.id_empleado)  # Alias para camelCase
    idOficina: int = strawberry.field(name="idOficina", resolver=lambda self: self.id_oficina)  # Alias para camelCase

    @strawberry.field
    def oficina(self, info) -> Optional["OficinaType"]:
        return info.context["db"].query(Oficina).filter(Oficina.id_oficina == self.id_oficina).first()

    @classmethod
    def from_model(cls, model: Empleado) -> "EmpleadoType":
        return cls(id_empleado=model.id_empleado, nombre=model.nombre, tipo_empleado=model.tipo_empleado, tipo_profesor=model.tipo_profesor, id_oficina=model.id_oficina)

# -------------------------
# Inputs para Mutations
# -------------------------
@strawberry.input
class AreaInput:
    nombre: str

@strawberry.input
class SalonInput:
    codigo: str
    capacidad: int
    descripcion: str

@strawberry.input
class OficinaInput:
    codigo: str
    nombre: str
    id_area: int

@strawberry.input
class EmpleadoInput:
    nombre: str
    tipo_empleado: str
    tipo_profesor: Optional[str] = None
    id_oficina: int  # Agregado para FK

# -------------------------
# Queries
# -------------------------
@strawberry.type
class Query:
    @strawberry.field
    def areas(self, info) -> List[AreaType]:
        db: Session = info.context["db"]
        return [AreaType.from_model(a) for a in db.query(Area).options(joinedload(Area.oficinas)).all()]

    @strawberry.field
    def empleados(self, info) -> List[EmpleadoType]:
        db: Session = info.context["db"]
        return [EmpleadoType.from_model(e) for e in db.query(Empleado).options(joinedload(Empleado.oficina)).all()]

    @strawberry.field
    def salones(self, info) -> List[SalonType]:
        db: Session = info.context["db"]
        return [SalonType.from_model(s) for s in db.query(Salon).all()]

    @strawberry.field
    def oficinas(self, info) -> List[OficinaType]:
        db: Session = info.context["db"]
        return [OficinaType.from_model(o) for o in db.query(Oficina).options(joinedload(Oficina.area), joinedload(Oficina.empleados)).all()]

# -------------------------
# Mutations
# -------------------------
@strawberry.type
class Mutation:
    # ---------- AREAS ----------
    @strawberry.mutation(name="createArea")
    def create_area(self, info, data: AreaInput) -> AreaType:
        db: Session = info.context["db"]
        nueva = Area(nombre=data.nombre)
        db.add(nueva)
        db.commit()
        db.refresh(nueva)
        return AreaType.from_model(nueva)

    @strawberry.mutation(name="updateArea")
    def update_area(self, info, id: int, data: AreaInput) -> Optional[AreaType]:
        db: Session = info.context["db"]
        area = db.query(Area).filter(Area.id_area == id).first()
        if not area:
            return None
        area.nombre = data.nombre
        db.commit()
        db.refresh(area)
        return AreaType.from_model(area)

    @strawberry.mutation(name="deleteArea")
    def delete_area(self, info, id: int) -> bool:
        db: Session = info.context["db"]
        area = db.query(Area).filter(Area.id_area == id).first()
        if not area:
            return False
        db.delete(area)
        db.commit()
        return True

    # ---------- OFICINAS ----------
    @strawberry.mutation(name="createOficina")
    def create_oficina(self, info, data: OficinaInput) -> OficinaType:
        db: Session = info.context["db"]
        # Verificar si id_area existe
        if not db.query(Area).filter(Area.id_area == data.id_area).first():
            raise ValueError("El id_area proporcionado no existe.")
        nueva = Oficina(codigo=data.codigo, nombre=data.nombre, id_area=data.id_area)
        db.add(nueva)
        db.commit()
        db.refresh(nueva)
        # Cargar la relación area con joinedload
        return OficinaType.from_model(db.query(Oficina).options(joinedload(Oficina.area)).filter(Oficina.id_oficina == nueva.id_oficina).first())

    @strawberry.mutation(name="updateOficina")
    def update_oficina(self, info, id: int, data: OficinaInput) -> Optional[OficinaType]:
        db: Session = info.context["db"]
        oficina = db.query(Oficina).filter(Oficina.id_oficina == id).first()
        if not oficina:
            return None
        # Verificar si id_area existe
        if not db.query(Area).filter(Area.id_area == data.id_area).first():
            raise ValueError("El id_area proporcionado no existe.")
        for k, v in data.__dict__.items():
            setattr(oficina, k, v)
        db.commit()
        db.refresh(oficina)
        # Cargar la relación area con joinedload
        return OficinaType.from_model(db.query(Oficina).options(joinedload(Oficina.area)).filter(Oficina.id_oficina == id).first())

    @strawberry.mutation(name="deleteOficina")
    def delete_oficina(self, info, id: int) -> bool:
        db: Session = info.context["db"]
        oficina = db.query(Oficina).filter(Oficina.id_oficina == id).first()
        if not oficina:
            return False
        db.delete(oficina)
        db.commit()
        return True

    # ---------- SALONES ----------
    @strawberry.mutation(name="createSalon")
    def create_salon(self, info, data: SalonInput) -> SalonType:
        db: Session = info.context["db"]
        nuevo = Salon(codigo=data.codigo, capacidad=data.capacidad, descripcion=data.descripcion)
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return SalonType.from_model(nuevo)

    @strawberry.mutation(name="updateSalon")
    def update_salon(self, info, id: int, data: SalonInput) -> Optional[SalonType]:
        db: Session = info.context["db"]
        salon = db.query(Salon).filter(Salon.id_salon == id).first()
        if not salon:
            return None
        for k, v in data.__dict__.items():
            setattr(salon, k, v)
        db.commit()
        db.refresh(salon)
        return SalonType.from_model(salon)

    @strawberry.mutation(name="deleteSalon")
    def delete_salon(self, info, id: int) -> bool:
        db: Session = info.context["db"]
        salon = db.query(Salon).filter(Salon.id_salon == id).first()
        if not salon:
            return False
        db.delete(salon)
        db.commit()
        return True

    # ---------- EMPLEADOS ----------
    @strawberry.mutation(name="createEmpleado")
    def create_empleado(self, info, data: EmpleadoInput) -> EmpleadoType:
        db: Session = info.context["db"]
        nuevo = Empleado(nombre=data.nombre, tipo_empleado=data.tipo_empleado, tipo_profesor=data.tipo_profesor, id_oficina=data.id_oficina)
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return EmpleadoType.from_model(nuevo)

    @strawberry.mutation(name="updateEmpleado")
    def update_empleado(self, info, id: str, data: EmpleadoInput) -> Optional[EmpleadoType]:
        db: Session = info.context["db"]
        empleado = db.query(Empleado).filter(Empleado.id_empleado == id).first()
        if not empleado:
            return None
        for k, v in data.__dict__.items():
            setattr(empleado, k, v)
        db.commit()
        db.refresh(empleado)
        return EmpleadoType.from_model(empleado)

    @strawberry.mutation(name="deleteEmpleado")
    def delete_empleado(self, info, id: str) -> bool:
        db: Session = info.context["db"]
        empleado = db.query(Empleado).filter(Empleado.id_empleado == id).first()
        if not empleado:
            return False
        db.delete(empleado)
        db.commit()
        return True

# -------------------------
# Schema & Router
# -------------------------
schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema, context_getter=lambda: {"db": next(get_db())})

print("Schema cargado con AreaType: id_area, idArea (alias)")  # Depuración para confirmar recarga