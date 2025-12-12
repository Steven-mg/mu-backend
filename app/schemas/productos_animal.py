from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class ProductosAnimalBase(BaseModel):
    id_producto: int
    id_animal: int
    cantidad: float
    fecha: date

class ProductosAnimal(ProductosAnimalBase):
    id_produccion: int
    notas_produccion: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

