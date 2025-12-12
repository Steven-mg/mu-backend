from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class AnimalBase(BaseModel):
    nombre_animal: str
    id_raza: int
    fecha_nacimiento: date
    sexo: str
    id_finca: int

class AnimalCreate(AnimalBase):
    id_potrero: Optional[int] = None

class AnimalUpdate(BaseModel):
    nombre_animal: Optional[str] = None
    id_raza: Optional[int] = None
    fecha_nacimiento: Optional[date] = None
    sexo: Optional[str] = None
    id_finca: Optional[int] = None
    id_potrero: Optional[int] = None

class Animal(BaseModel):
    id_animal: int
    nombre_animal: str
    id_raza: int
    fecha_nacimiento: date
    sexo: str
    id_finca: int
    id_potrero: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)

