from pydantic import BaseModel, ConfigDict

class EstadoReproductivo(BaseModel):
    id_estado_reprod: int
    descripcion: str

    model_config = ConfigDict(from_attributes=True)

