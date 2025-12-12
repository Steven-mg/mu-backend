from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class GrupoAnimalBase(BaseModel):
    nombre_grupo: str
    id_finca: int

class GrupoAnimal(GrupoAnimalBase):
    id_grupo: int
    fecha_creacion: date
    descripcion: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

