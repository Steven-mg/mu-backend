from sqlalchemy import Column, SmallInteger, String, Numeric
from sqlalchemy.orm import relationship
from ..db.database import Base

class Finca(Base):
    __tablename__ = 'finca'

    id_finca = Column(SmallInteger, primary_key=True)
    nombre_finca = Column(String(30), nullable=False)
    localizacion = Column(String(100), nullable=True)
    latitud = Column(Numeric(10, 6), nullable=True)
    longitud = Column(Numeric(10, 6), nullable=True)
    correo = Column(String(60), nullable=False)
    telefono = Column(String(15), nullable=True)
    nombreEncargado = Column(String(40), nullable=True)
    pais = Column(String(50), nullable=True)
    departamento = Column(String(50), nullable=True)
    ciudad = Column(String(50), nullable=True)

    animales = relationship('Animal', back_populates='finca')
    potreros = relationship('Potrero', back_populates='finca')
