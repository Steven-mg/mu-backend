from sqlalchemy import Column, Integer, SmallInteger, Boolean, DateTime, ForeignKey
from datetime import datetime
from ..db.database import Base

class PermisoFincaUsuario(Base):
    __tablename__ = 'permiso_finca_usuario'

    id = Column(Integer, primary_key=True)
    trabajador_id = Column(Integer, ForeignKey('trabajador.id_trabajador', ondelete='CASCADE'), nullable=False)
    finca_id = Column(SmallInteger, ForeignKey('finca.id_finca', ondelete='CASCADE'), nullable=False)
    crear_potreros = Column(Boolean, nullable=False, default=False)
    agregar_animales = Column(Boolean, nullable=False, default=False)
    eliminar_animales = Column(Boolean, nullable=False, default=False)
    crear_usuarios_ligados = Column(Boolean, nullable=False, default=False)
    actualizar_datos_usuario = Column(Boolean, nullable=False, default=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
