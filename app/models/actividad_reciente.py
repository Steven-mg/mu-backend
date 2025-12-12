from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from ..db.database import Base

class ActividadReciente(Base):
    __tablename__ = 'actividad_reciente'

    id_actividad = Column(Integer, primary_key=True, autoincrement=True)
    usuario_id = Column(Integer, ForeignKey('usuario.id'), nullable=False)
    accion = Column(String(50), nullable=False)
    elemento = Column(String(100), nullable=False)
    fecha = Column(DateTime, nullable=False, default=datetime.utcnow)

    usuario = relationship('Usuario', backref='actividades')
