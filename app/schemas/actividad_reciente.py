from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ActividadRecienteBase(BaseModel):
    usuario_id: int
    accion: str
    elemento: str

class ActividadReciente(ActividadRecienteBase):
    id_actividad: int
    fecha: datetime

    model_config = ConfigDict(from_attributes=True)

