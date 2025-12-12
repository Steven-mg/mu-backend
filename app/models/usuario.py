from sqlalchemy import Column, Integer, SmallInteger, String, LargeBinary
from sqlalchemy.orm import relationship
from ..db.database import Base

class Usuario(Base):
    __tablename__ = 'usuario'

    id = Column(Integer, primary_key=True)
    nik_name = Column(String(50), nullable=False)
    nombres = Column(String(50), nullable=True)
    apellidos = Column(String(50), nullable=True)
    correo = Column(String(120), nullable=False)
    contraseña = Column(String(255), nullable=True)
    tipo_usuario = Column(SmallInteger, nullable=False)
    direccion = Column(String(30), nullable=True)
    telefono = Column(String(15), nullable=True)
    pais = Column(String(50), nullable=True)
    departamento = Column(String(50), nullable=True)
    ciudad = Column(String(50), nullable=True)
    foto_usuario = Column(LargeBinary, nullable=True)

