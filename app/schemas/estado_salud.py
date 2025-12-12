from pydantic import BaseModel, ConfigDict

class EstadoSalud(BaseModel):
    id_estado_salud: int
    descripcion: str

    model_config = ConfigDict(from_attributes=True)

