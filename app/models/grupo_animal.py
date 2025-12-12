from sqlalchemy import Column, SmallInteger, String, Date, Text, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from ..db.database import Base

class GrupoAnimal(Base):
    __tablename__ = 'grupo_animal'

    id_grupo = Column(SmallInteger, primary_key=True)
    nombre_grupo = Column(String(50), nullable=False)
    id_finca = Column(SmallInteger, ForeignKey('finca.id_finca'), nullable=False)
    fecha_creacion = Column(Date, nullable=False, default=datetime.utcnow)
    descripcion = Column(Text, nullable=True)

    finca = relationship('Finca', backref='grupos_animales')
    animales = relationship('Animal', secondary='animal_grupo', backref='grupos')
