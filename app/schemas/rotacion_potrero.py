from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class RotacionPotreroBase(BaseModel):
    id_potrero: int
    id_grupo_animal: Optional[int] = None
    fecha_inicio: date
    tipo_uso: str

class RotacionPotrero(RotacionPotreroBase):
    id_rotacion: int
    fecha_fin: Optional[date] = None
    observaciones: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

