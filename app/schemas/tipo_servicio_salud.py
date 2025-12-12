from pydantic import BaseModel, ConfigDict
from typing import Optional

class TipoServicioSaludBase(BaseModel):
    nombre_servicio: str
    categoria: str

class TipoServicioSalud(TipoServicioSaludBase):
    id_tipo_salud: int
    descripcion: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

