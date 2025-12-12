from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class ReporteBase(BaseModel):
    titulo: str
    tipo_reporte: str
    formato: str
    usuario_id: int

class Reporte(ReporteBase):
    id_reporte: int
    descripcion: Optional[str] = None
    fecha_generacion: datetime
    finca_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)

