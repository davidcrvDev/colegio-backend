from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from ..database import Base

class Area(Base):
    __tablename__ = "area"
    id_area = Column(Integer, primary_key=True)
    nombre = Column(String(100), unique=True, nullable=False)
    oficinas = relationship("Oficina", back_populates="area")

class Oficina(Base):
    __tablename__ = "oficina"
    id_oficina = Column(Integer, primary_key=True)
    codigo = Column(String(50), unique=True, nullable=False)
    nombre = Column(String(150), nullable=False)
    id_area = Column(Integer, ForeignKey("area.id_area"))
    area = relationship("Area", back_populates="oficinas")
    empleados = relationship("Empleado", back_populates="oficina")

class Empleado(Base):
    __tablename__ = "empleado"
    id_empleado = Column(String(50), primary_key=True)
    nombre = Column(String(180), nullable=False)
    tipo_empleado = Column(String(20), nullable=False)
    tipo_profesor = Column(String(20))
    id_oficina = Column(Integer, ForeignKey("oficina.id_oficina"))
    oficina = relationship("Oficina", back_populates="empleados")

class Salon(Base):
    __tablename__ = "salon"
    id_salon = Column(Integer, primary_key=True)
    codigo = Column(String(20), unique=True, nullable=False)
    capacidad = Column(Integer)
    descripcion = Column(Text)