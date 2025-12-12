from pydantic import BaseModel, ConfigDict
from typing import Optional

class FincaBase(BaseModel):
    nombre_finca: str

class Finca(BaseModel):
    id_finca: int
    nombre_finca: str
    localizacion: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

