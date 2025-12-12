from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date, datetime

class DocumentoGeneticoBase(BaseModel):
    id_animal: int
    nombre_documento: str
    tipo_documento: str

class DocumentoGenetico(DocumentoGeneticoBase):
    id_documento: int
    fecha_emision: Optional[date] = None
    entidad_emisora: Optional[str] = None
    fecha_registro: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

