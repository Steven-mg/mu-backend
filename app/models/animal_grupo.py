from sqlalchemy import Column, Integer, SmallInteger, Date, ForeignKey
from ..db.database import Base

class AnimalGrupo(Base):
    __tablename__ = 'animal_grupo'

    id = Column(Integer, primary_key=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    id_grupo = Column(SmallInteger, ForeignKey('grupo_animal.id_grupo', ondelete='CASCADE'), nullable=False)
    fecha_asignacion = Column(Date, nullable=False)
