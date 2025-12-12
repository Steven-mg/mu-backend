from sqlalchemy import Column, Integer, SmallInteger, DateTime, Text, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from ..db.database import Base

class HistorialEstadoSalud(Base):
    __tablename__ = 'historial_estado_salud'

    id_historial_salud = Column(Integer, primary_key=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    id_estado_salud = Column(SmallInteger, ForeignKey('estado_salud.id_estado_salud'), nullable=False)
    fecha_cambio = Column(DateTime, nullable=True, default=datetime.utcnow)
    observaciones = Column(Text, nullable=True)

    animal = relationship('Animal', backref='historial_salud')
    estado_salud = relationship('EstadoSalud', backref='historiales')
