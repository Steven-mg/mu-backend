from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

class UsuarioBase(BaseModel):
    nik_name: str
    correo: EmailStr

class UsuarioCreate(UsuarioBase):
    contraseña: Optional[str] = None
    tipo_usuario: int

class UsuarioUpdate(BaseModel):
    nik_name: Optional[str] = None
    nombres: Optional[str] = None
    apellidos: Optional[str] = None
    correo: Optional[EmailStr] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    pais: Optional[str] = None
    departamento: Optional[str] = None
    ciudad: Optional[str] = None

class Usuario(BaseModel):
    id: int
    nik_name: str
    nombres: Optional[str] = None
    apellidos: Optional[str] = None
    correo: EmailStr
    tipo_usuario: int
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    pais: Optional[str] = None
    departamento: Optional[str] = None
    ciudad: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

