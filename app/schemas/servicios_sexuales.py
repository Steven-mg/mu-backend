from pydantic import BaseModel, ConfigDict

class ServiciosSexualesBase(BaseModel):
    id_servicioanimal: int
    id_animal: int
    id_veterinario: int

class ServiciosSexuales(ServiciosSexualesBase):
    id_servicio: int

    model_config = ConfigDict(from_attributes=True)

