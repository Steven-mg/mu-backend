from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class ServiciosSaludBase(BaseModel):
    id_animal: int
    id_tipo_salud: int
    id_veterinario: int
    fecha_servicio: date

class ServiciosSalud(ServiciosSaludBase):
    id_servicio_salud: int
    fecha_proximo: Optional[date] = None
    dosis: Optional[str] = None
    observaciones: Optional[str] = None
    costo: float

    model_config = ConfigDict(from_attributes=True)

