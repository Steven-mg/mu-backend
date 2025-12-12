from sqlalchemy import Column, Integer, SmallInteger, DateTime, Text, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from ..db.database import Base

class HistorialEstadoReproductivo(Base):
    __tablename__ = 'historial_estado_reproductivo'

    id_historial_reprod = Column(Integer, primary_key=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    id_estado_reprod = Column(SmallInteger, ForeignKey('estado_reproductivo.id_estado_reprod'), nullable=False)
    fecha_cambio = Column(DateTime, nullable=True, default=datetime.utcnow)
    observaciones = Column(Text, nullable=True)

    animal = relationship('Animal', backref='historial_reproductivo')
    estado_reproductivo = relationship('EstadoReproductivo', backref='historiales')
