from sqlalchemy import Column, SmallInteger, String, Integer, Boolean, Enum, Text
from sqlalchemy.orm import relationship
from ..db.database import Base

class TipoServicioSalud(Base):
    __tablename__ = 'tipo_servicio_salud'

    id_tipo_salud = Column(SmallInteger, primary_key=True)
    nombre_servicio = Column(String(50), nullable=False)
    descripcion = Column(Text, nullable=True)
    categoria = Column(Enum('Vacunación', 'Desparasitación', 'Tratamiento médico', 'Suplemento', 'Cirugía', 'Control preventivo'), nullable=False)
    frecuencia_recomendada = Column(String(30), nullable=True)
    aplica_a_sexo = Column(Enum('macho', 'hembra', 'ambos'), nullable=True)
    duracion_efecto_dias = Column(Integer, nullable=True)
    edad_minima_aplicacion = Column(Integer, nullable=True)
    requiere_veterinario = Column(Boolean, nullable=True)

    servicios = relationship('ServiciosSalud', back_populates='tipo_servicio')
