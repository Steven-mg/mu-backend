from sqlalchemy import Column, SmallInteger, String, Enum
from sqlalchemy.orm import relationship
from ..db.database import Base

class TipoServicioSexual(Base):
    __tablename__ = 'tipo_servicio_sexual'

    id_servicio = Column(SmallInteger, primary_key=True)
    nombre_servicio = Column(String(40), nullable=False)
    descripcion_servicio = Column(String(200), nullable=False)
    aplica_a_sexo = Column(Enum('macho', 'hembra', 'ambos'), nullable=True)

    servicios = relationship('ServiciosSexuales', back_populates='tipo_servicio')
