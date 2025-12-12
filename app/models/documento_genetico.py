from sqlalchemy import Column, Integer, SmallInteger, String, Text, Date, DateTime, LargeBinary, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class DocumentoGenetico(Base):
    __tablename__ = 'documentos_geneticos'

    id_documento = Column(Integer, primary_key=True, autoincrement=True)
    id_animal = Column(SmallInteger, ForeignKey('animal.id_animal', ondelete='CASCADE'), nullable=False)
    nombre_documento = Column(String(100), nullable=False)
    tipo_documento = Column(Enum('pedigri', 'prueba_adn', 'certificado_raza'), nullable=False)
    descripcion = Column(Text, nullable=True)
    fecha_emision = Column(Date, nullable=True)
    entidad_emisora = Column(String(100), nullable=True)
    fecha_registro = Column(DateTime, nullable=True, default=datetime.utcnow)
    archivo = Column(LargeBinary, nullable=False)

    animal = relationship('Animal', backref='documentos_geneticos')
