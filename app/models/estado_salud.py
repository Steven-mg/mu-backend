from sqlalchemy import Column, SmallInteger, String
from ..db.database import Base

class EstadoSalud(Base):
    __tablename__ = 'estado_salud'

    id_estado_salud = Column(SmallInteger, primary_key=True)
    descripcion = Column(String(20), nullable=False)
