from sqlalchemy import Column, Integer, SmallInteger, Date, String, DECIMAL, ForeignKey, Text
from sqlalchemy.orm import relationship
from ..db.database import Base

class ServiciosSalud(Base):
    __tablename__ = 'servicios_salud'

    id_servicio_salud = Column(Integer, primary_key=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    id_tipo_salud = Column(SmallInteger, ForeignKey('tipo_servicio_salud.id_tipo_salud'), nullable=False)
    id_veterinario = Column(Integer, ForeignKey('trabajador.id_trabajador'), nullable=False)
    fecha_servicio = Column(Date, nullable=False)
    fecha_proximo = Column(Date, nullable=True)
    dosis = Column(String(50), nullable=True)
    observaciones = Column(Text, nullable=True)
    costo = Column(DECIMAL(8, 2), nullable=False)

    trabajador = relationship('Trabajador', backref='servicios_salud')
    tipo_servicio = relationship('TipoServicioSalud', back_populates='servicios')
