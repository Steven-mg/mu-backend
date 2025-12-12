from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, SmallInteger, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from ..db.database import Base

class Reporte(Base):
    __tablename__ = 'reporte'

    id_reporte = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(100), nullable=False)
    descripcion = Column(Text, nullable=True)
    fecha_generacion = Column(DateTime, nullable=False, default=datetime.utcnow)
    tipo_reporte = Column(Enum('ganado', 'produccion', 'salud', 'financiero', 'general'), nullable=False)
    formato = Column(Enum('pdf', 'excel', 'csv', 'html'), nullable=False, default='pdf')
    usuario_id = Column(Integer, ForeignKey('usuario.id'), nullable=False)
    finca_id = Column(SmallInteger, ForeignKey('finca.id_finca'), nullable=True)

    usuario = relationship('Usuario', backref='reportes')
    finca = relationship('Finca', backref='reportes')
