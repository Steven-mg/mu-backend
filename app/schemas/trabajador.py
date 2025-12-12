from pydantic import BaseModel, ConfigDict
from typing import Optional

class TrabajadorBase(BaseModel):
    usuario: str
    nombre: str
    apellido: str
    documento: str
    rol: str

class TrabajadorCreate(TrabajadorBase):
    id_jefe: int
    telefono: Optional[str] = None
    correo: Optional[str] = None

class TrabajadorUpdate(BaseModel):
    usuario: Optional[str] = None
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    documento: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    rol: Optional[str] = None
    estado: Optional[str] = None

class Trabajador(BaseModel):
    id_trabajador: int
    id_jefe: int
    usuario: str
    nombre: str
    apellido: str
    documento: str
    telefono: Optional[str] = None
    correo: Optional[str] = None
    rol: str
    estado: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

