# app/graphql.py
import strawberry
from typing import List, Optional
from strawberry.fastapi import GraphQLRouter
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.base import Area, Salon, Oficina, Empleado

# -------------------------
# Definición de Tipos GraphQL
# -------------------------
@strawberry.type
class EmpleadoType:
    id_empleado: int
    nombre: str
    tipo_empleado: str
    tipo_profesor: Optional[str]


@strawberry.type
class OficinaType:
    id_oficina: int
    codigo: str
    nombre: str
    empleados: List[EmpleadoType]


@strawberry.type
class SalonType:
    id_salon: int
    codigo: str
    capacidad: int
    descripcion: str


@strawberry.type
class AreaType:
    id_area: int
    nombre: str
    oficinas: List[OficinaType]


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


@strawberry.input
class EmpleadoInput:
    nombre: str
    tipo_empleado: str
    tipo_profesor: Optional[str] = None


# -------------------------
# Queries
# -------------------------
@strawberry.type
class Query:
    @strawberry.field
    def areas(self) -> List[AreaType]:
        db: Session = SessionLocal()
        try:
            return db.query(Area).all()
        finally:
            db.close()

    @strawberry.field
    def empleados(self) -> List[EmpleadoType]:
        db: Session = SessionLocal()
        try:
            return db.query(Empleado).all()
        finally:
            db.close()

    @strawberry.field
    def salones(self) -> List[SalonType]:
        db: Session = SessionLocal()
        try:
            return db.query(Salon).all()
        finally:
            db.close()

    @strawberry.field
    def oficinas(self) -> List[OficinaType]:
        db: Session = SessionLocal()
        try:
            return db.query(Oficina).all()
        finally:
            db.close()


# -------------------------
# Mutations
# -------------------------
@strawberry.type
class Mutation:
    # ---------- AREAS ----------
    @strawberry.mutation
    def create_area(self, data: AreaInput) -> AreaType:
        db: Session = SessionLocal()
        try:
            nueva = Area(nombre=data.nombre)
            db.add(nueva)
            db.commit()
            db.refresh(nueva)
            return nueva
        finally:
            db.close()

    @strawberry.mutation
    def update_area(self, id: int, data: AreaInput) -> Optional[AreaType]:
        db: Session = SessionLocal()
        try:
            area = db.query(Area).filter(Area.id_area == id).first()
            if not area:
                return None
            area.nombre = data.nombre
            db.commit()
            db.refresh(area)
            return area
        finally:
            db.close()

    @strawberry.mutation
    def delete_area(self, id: int) -> bool:
        db: Session = SessionLocal()
        try:
            area = db.query(Area).filter(Area.id_area == id).first()
            if not area:
                return False
            db.delete(area)
            db.commit()
            return True
        finally:
            db.close()

    # ---------- SALONES ----------
    @strawberry.mutation
    def create_salon(self, data: SalonInput) -> SalonType:
        db: Session = SessionLocal()
        try:
            nuevo = Salon(**data.__dict__)
            db.add(nuevo)
            db.commit()
            db.refresh(nuevo)
            return nuevo
        finally:
            db.close()

    @strawberry.mutation
    def update_salon(self, id: int, data: SalonInput) -> Optional[SalonType]:
        db: Session = SessionLocal()
        try:
            salon = db.query(Salon).filter(Salon.id_salon == id).first()
            if not salon:
                return None
            for k, v in data.__dict__.items():
                setattr(salon, k, v)
            db.commit()
            db.refresh(salon)
            return salon
        finally:
            db.close()

    @strawberry.mutation
    def delete_salon(self, id: int) -> bool:
        db: Session = SessionLocal()
        try:
            salon = db.query(Salon).filter(Salon.id_salon == id).first()
            if not salon:
                return False
            db.delete(salon)
            db.commit()
            return True
        finally:
            db.close()

    # ---------- OFICINAS ----------
    @strawberry.mutation
    def create_oficina(self, data: OficinaInput) -> OficinaType:
        db: Session = SessionLocal()
        try:
            nueva = Oficina(**data.__dict__)
            db.add(nueva)
            db.commit()
            db.refresh(nueva)
            return nueva
        finally:
            db.close()

    @strawberry.mutation
    def update_oficina(self, id: int, data: OficinaInput) -> Optional[OficinaType]:
        db: Session = SessionLocal()
        try:
            oficina = db.query(Oficina).filter(Oficina.id_oficina == id).first()
            if not oficina:
                return None
            for k, v in data.__dict__.items():
                setattr(oficina, k, v)
            db.commit()
            db.refresh(oficina)
            return oficina
        finally:
            db.close()

    @strawberry.mutation
    def delete_oficina(self, id: int) -> bool:
        db: Session = SessionLocal()
        try:
            oficina = db.query(Oficina).filter(Oficina.id_oficina == id).first()
            if not oficina:
                return False
            db.delete(oficina)
            db.commit()
            return True
        finally:
            db.close()

    # ---------- EMPLEADOS ----------
    @strawberry.mutation
    def create_empleado(self, data: EmpleadoInput) -> EmpleadoType:
        db: Session = SessionLocal()
        try:
            nuevo = Empleado(**data.__dict__)
            db.add(nuevo)
            db.commit()
            db.refresh(nuevo)
            return nuevo
        finally:
            db.close()

    @strawberry.mutation
    def update_empleado(self, id: int, data: EmpleadoInput) -> Optional[EmpleadoType]:
        db: Session = SessionLocal()
        try:
            empleado = db.query(Empleado).filter(Empleado.id_empleado == id).first()
            if not empleado:
                return None
            for k, v in data.__dict__.items():
                setattr(empleado, k, v)
            db.commit()
            db.refresh(empleado)
            return empleado
        finally:
            db.close()

    @strawberry.mutation
    def delete_empleado(self, id: int) -> bool:
        db: Session = SessionLocal()
        try:
            empleado = db.query(Empleado).filter(Empleado.id_empleado == id).first()
            if not empleado:
                return False
            db.delete(empleado)
            db.commit()
            return True
        finally:
            db.close()


# -------------------------
# Schema & Router
# -------------------------
schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)
