from pydantic import BaseModel, ConfigDict
from typing import Optional

class UsuarioFincaBase(BaseModel):
    usuario_id: int
    finca_id: int

class UsuarioFinca(UsuarioFincaBase):
    id: int
    rol_en_finca: Optional[int] = None
    puede_editar: Optional[bool] = None
    estado_asignacion: str

    model_config = ConfigDict(from_attributes=True)

