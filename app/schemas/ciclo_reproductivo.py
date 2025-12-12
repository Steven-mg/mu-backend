from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class CicloReproductivoBase(BaseModel):
    id_animal: int
    fecha_inicio: date
    tipo_ciclo: str

class CicloReproductivo(CicloReproductivoBase):
    id_ciclo: int
    fecha_fin: Optional[date] = None
    duracion_esperada: Optional[int] = None
    notas: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

