from sqlalchemy import Column, Integer, SmallInteger, Boolean, Enum, ForeignKey
from ..db.database import Base

class UsuarioFinca(Base):
    __tablename__ = 'usuario_finca'

    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey('usuario.id', ondelete='CASCADE'), nullable=False)
    finca_id = Column(SmallInteger, ForeignKey('finca.id_finca', ondelete='CASCADE'), nullable=False)
    rol_en_finca = Column(SmallInteger, nullable=True)
    puede_editar = Column(Boolean, nullable=True)
    estado_asignacion = Column(Enum('asignado', 'no_asignado'), nullable=False)
