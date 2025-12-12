from sqlalchemy import Column, SmallInteger, ForeignKey, Integer
from sqlalchemy.orm import relationship
from ..db.database import Base

class ServiciosSexuales(Base):
    __tablename__ = 'servicios_sexuales'

    id_servicio = Column(SmallInteger, primary_key=True)
    id_servicioanimal = Column(SmallInteger, ForeignKey('tipo_servicio_sexual.id_servicio'), nullable=False)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal'), nullable=False)
    id_veterinario = Column(Integer, ForeignKey('trabajador.id_trabajador'), nullable=False)

    tipo_servicio = relationship('TipoServicioSexual', back_populates='servicios')
    animal = relationship('Animal', backref='servicios_sexuales')
    trabajador = relationship('Trabajador', backref='servicios_sexuales')
