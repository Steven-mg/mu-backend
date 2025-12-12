from sqlalchemy import Column, SmallInteger, String, Date, Enum, LargeBinary, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class Animal(Base):
    __tablename__ = 'animal'

    id_animal = Column(SmallInteger, primary_key=True)
    nombre_animal = Column(String(15), nullable=False)
    id_raza = Column(SmallInteger, ForeignKey('raza.id_raza'), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    sexo = Column(String(6), nullable=False)
    id_finca = Column(SmallInteger, ForeignKey('finca.id_finca', ondelete='CASCADE'), nullable=False)
    id_potrero = Column(SmallInteger, ForeignKey('potrero.id_potrero'), nullable=True)
    id_padre = Column(SmallInteger, ForeignKey('animal.id_animal'), nullable=True)
    id_madre = Column(SmallInteger, ForeignKey('animal.id_animal'), nullable=True)
    ubicacion_animal = Column(Enum('en finca', 'fuera de la finca', 'desconocido'), nullable=False)
    origen = Column(Enum('nacido_en_finca', 'comprado', 'otro'), nullable=True)
    id_estado_reprod = Column(SmallInteger, ForeignKey('estado_reproductivo.id_estado_reprod'), nullable=True)
    foto_animal = Column(LargeBinary, nullable=True)

    raza = relationship('Raza', backref='animales')
    finca = relationship('Finca', back_populates='animales')
    potrero = relationship('Potrero', back_populates='animales')
    estado_reproductivo = relationship('EstadoReproductivo', back_populates='animales')
    padre = relationship('Animal', remote_side=[id_animal], foreign_keys=[id_padre])
    madre = relationship('Animal', remote_side=[id_animal], foreign_keys=[id_madre])
