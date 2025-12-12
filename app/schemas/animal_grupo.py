from pydantic import BaseModel, ConfigDict
from datetime import date

class AnimalGrupoBase(BaseModel):
    id_animal: int
    id_grupo: int
    fecha_asignacion: date

class AnimalGrupo(AnimalGrupoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

