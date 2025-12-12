from sqlalchemy import Column, SmallInteger, String, Float, Enum
from sqlalchemy.orm import relationship
from ..db.database import Base

class Raza(Base):
    __tablename__ = 'raza'

    id_raza = Column(SmallInteger, primary_key=True)
    nombre_raza = Column(String(30), nullable=False)
    produccion_leche_dia_min = Column(Float, nullable=False, default=0)
    produccion_leche_dia_max = Column(Float, nullable=False, default=0)
    peso_nacimiento_kg = Column(Float, nullable=True)
    madurez_sexual_hembras_meses = Column(SmallInteger, nullable=True)
    tipo_raza = Column(String(20), nullable=False)
    expectativa_vida_anos = Column(SmallInteger, nullable=False)
    adaptabilidad_clima = Column(String(20), nullable=False)
    notas = Column(String(250), nullable=True)
    variacion_genetica = Column(Enum('Alta', 'Media', 'Baja'), nullable=True)
    madurez_sexual_machos_meses = Column(SmallInteger, nullable=True)

