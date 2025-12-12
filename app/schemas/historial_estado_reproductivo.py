from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class HistorialEstadoReproductivoBase(BaseModel):
    id_animal: int
    id_estado_reprod: int

class HistorialEstadoReproductivo(HistorialEstadoReproductivoBase):
    id_historial_reprod: int
    fecha_cambio: Optional[datetime] = None
    observaciones: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

