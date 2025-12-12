from pydantic import BaseModel, ConfigDict

class ProductoBase(BaseModel):
    nombre_producto: str
    descripcion_producto: str

class Producto(BaseModel):
    id_producto: int
    nombre_producto: str
    descripcion_producto: str

    model_config = ConfigDict(from_attributes=True)

