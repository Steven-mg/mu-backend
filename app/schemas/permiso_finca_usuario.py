from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class PermisoFincaUsuarioBase(BaseModel):
    trabajador_id: int
    finca_id: int

class PermisoFincaUsuario(PermisoFincaUsuarioBase):
    id: int
    crear_potreros: bool
    agregar_animales: bool
    eliminar_animales: bool
    crear_usuarios_ligados: bool
    actualizar_datos_usuario: bool
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

