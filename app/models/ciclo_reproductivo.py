from sqlalchemy import Column, Integer, SmallInteger, Date, Enum, Text, ForeignKey
from ..db.database import Base

class CicloReproductivo(Base):
    __tablename__ = 'ciclo_reproductivo'

    id_ciclo = Column(Integer, primary_key=True, autoincrement=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    fecha_inicio = Column(Date, nullable=False)
    fecha_fin = Column(Date, nullable=True)
    tipo_ciclo = Column(Enum('celo', 'gestación', 'lactancia', 'descanso'), nullable=False)
    duracion_esperada = Column(Integer, nullable=True)
    notas = Column(Text, nullable=True)
