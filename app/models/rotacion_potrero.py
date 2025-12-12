from sqlalchemy import Column, Integer, SmallInteger, Date, Enum, Text, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class RotacionPotrero(Base):
    __tablename__ = 'rotacion_potrero'

    id_rotacion = Column(Integer, primary_key=True)
    id_potrero = Column(SmallInteger, ForeignKey('potrero.id_potrero', ondelete='CASCADE'), nullable=False)
    id_grupo_animal = Column(SmallInteger, ForeignKey('grupo_animal.id_grupo'), nullable=True)
    fecha_inicio = Column(Date, nullable=False)
    fecha_fin = Column(Date, nullable=True)
    tipo_uso = Column(Enum('pastoreo', 'descanso', 'siembra', 'fertilización', 'mantenimiento'), nullable=False)
    observaciones = Column(Text, nullable=True)
    

    potrero = relationship('Potrero', back_populates='rotaciones')
    grupo_animal = relationship('GrupoAnimal', backref='rotaciones')
