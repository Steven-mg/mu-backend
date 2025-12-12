from sqlalchemy import Column, SmallInteger, String, Integer
from sqlalchemy.orm import relationship
from ..db.database import Base

class EstadoReproductivo(Base):
    __tablename__ = 'estado_reproductivo'

    id_estado_reprod = Column(SmallInteger, primary_key=True)
    descripcion = Column(String(20), nullable=False)
    duracion_promedio = Column(Integer, nullable=True)
    intervalo_entre_ciclos = Column(Integer, nullable=True)

    animales = relationship('Animal', back_populates='estado_reproductivo')
