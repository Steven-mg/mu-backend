from sqlalchemy import Column, SmallInteger, String
from sqlalchemy.orm import relationship
from ..db.database import Base

class Productos(Base):
    __tablename__ = 'productos'

    id_producto = Column(SmallInteger, primary_key=True)
    nombre_producto = Column(String(20), nullable=False)
    descripcion_producto = Column(String(300), nullable=False)
    tipo_cantidad = Column(SmallInteger, nullable=True)

    productos_animal = relationship('ProductosAnimal', back_populates='producto')
