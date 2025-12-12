from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class PotreroBase(BaseModel):
    nombre_potrero: str
    id_finca: int
    extension: float

class Potrero(PotreroBase):
    id_potrero: int
    capacidad_animal: Optional[int] = None
    tipo_pasto: Optional[str] = None
    estado: str
    fecha_ultima_rotacion: Optional[date] = None
    notas: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

