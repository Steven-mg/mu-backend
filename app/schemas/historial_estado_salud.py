from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class HistorialEstadoSaludBase(BaseModel):
    id_animal: int
    id_estado_salud: int

class HistorialEstadoSalud(HistorialEstadoSaludBase):
    id_historial_salud: int
    fecha_cambio: Optional[datetime] = None
    observaciones: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

