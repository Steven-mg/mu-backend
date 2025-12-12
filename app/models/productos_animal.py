from sqlalchemy import Column, Integer, SmallInteger, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class ProductosAnimal(Base):
    __tablename__ = 'productos_animal'

    id_produccion = Column(Integer, primary_key=True)
    id_producto = Column(SmallInteger, ForeignKey('productos.id_producto'), nullable=False)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    cantidad = Column(Float, nullable=False)
    fecha = Column(Date, nullable=False)
    notas_produccion = Column(String(250), nullable=True)

    producto = relationship('Productos', back_populates='productos_animal')
    animal = relationship('Animal', backref='productos_animal')
