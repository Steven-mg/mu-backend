from pydantic import BaseModel, ConfigDict
from typing import Optional

class TipoServicioSexualBase(BaseModel):
    nombre_servicio: str

class TipoServicioSexual(TipoServicioSexualBase):
    id_servicio: int
    descripcion_servicio: str
    aplica_a_sexo: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

