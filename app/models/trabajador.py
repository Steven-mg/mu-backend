from sqlalchemy import Column, Integer, String, LargeBinary, DateTime, Enum, ForeignKey
from ..db.database import Base

class Trabajador(Base):
    __tablename__ = 'trabajador'

    id_trabajador = Column(Integer, primary_key=True, autoincrement=True)
    id_jefe = Column(Integer, nullable=False)
    usuario_id = Column(Integer, ForeignKey('usuario.id'), nullable=True)
    dueno_id = Column(Integer, ForeignKey('usuario.id'), nullable=True)
    usuario = Column(String(50), nullable=False)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    documento = Column(String(20), nullable=False)
    telefono = Column(String(20), nullable=True)
    correo = Column(String(100), nullable=True)
    rol = Column(Enum('administrador', 'operario', 'veterinario'), nullable=False)
    fecha_registro = Column(DateTime, nullable=True)
    foto = Column(LargeBinary, nullable=True)
    estado = Column(Enum('activo', 'inactivo'), nullable=True, default='activo')
