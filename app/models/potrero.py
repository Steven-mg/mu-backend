from sqlalchemy import Column, SmallInteger, String, Date, Enum, Text, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class Potrero(Base):
    __tablename__ = 'potrero'

    id_potrero = Column(SmallInteger, primary_key=True)
    nombre_potrero = Column(String(50), nullable=False)
    id_finca = Column(SmallInteger, ForeignKey('finca.id_finca', ondelete='CASCADE'), nullable=False)
    extension = Column(Numeric(10, 2), nullable=False)
    capacidad_animal = Column(SmallInteger, nullable=True)
    tipo_pasto = Column(String(50), nullable=True)
    estado = Column(Enum('activo', 'descanso', 'mantenimiento'), nullable=False, default='activo')
    fecha_ultima_rotacion = Column(Date, nullable=True)
    notas = Column(Text, nullable=True)

    finca = relationship('Finca', back_populates='potreros')
    animales = relationship('Animal', back_populates='potrero')
    rotaciones = relationship('RotacionPotrero', back_populates='potrero')
