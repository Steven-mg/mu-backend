from pydantic import BaseModel, ConfigDict

class RazaBase(BaseModel):
    nombre_raza: str

class Raza(BaseModel):
    id_raza: int
    nombre_raza: str

    model_config = ConfigDict(from_attributes=True)

