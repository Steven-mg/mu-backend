from sqlalchemy import Column, Integer, SmallInteger, Float, Date, Enum, String, ForeignKey
from ..db.database import Base

class RegistroPeso(Base):
    __tablename__ = 'registro_peso'

    id_registro = Column(Integer, primary_key=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    fecha_registro = Column(Date, nullable=False)
    peso = Column(Float, nullable=False)
    tipo_momento = Column(Enum('nacimieto', 'destete', 'mensual', 'preparto', 'postparto', 'engorde', 'control sanitario'), nullable=False)
    notas = Column(String(250), nullable=True)
