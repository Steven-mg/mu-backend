from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class RegistroPesoBase(BaseModel):
    id_animal: int
    fecha_registro: date
    peso: float

class RegistroPeso(RegistroPesoBase):
    id_registro: int
    tipo_momento: str
    notas: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

