from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.servicios_salud import ServiciosSalud, ServiciosSaludBase
from ..crud import servicios_salud as servicios_crud

router = APIRouter(prefix="/servicios-salud", tags=["servicios-salud"])

@router.get("/", response_model=list[ServiciosSalud])
def list_servicios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return servicios_crud.list(db, skip=skip, limit=limit)

@router.get("/{servicio_id}", response_model=ServiciosSalud)
def get_servicio(servicio_id: int, db: Session = Depends(get_db)):
    obj = servicios_crud.get(db, servicio_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    return obj

@router.post("/", response_model=ServiciosSalud)
def create_servicio(payload: ServiciosSaludBase, db: Session = Depends(get_db)):
    return servicios_crud.create(db, payload)

@router.put("/{servicio_id}", response_model=ServiciosSalud)
def update_servicio(servicio_id: int, payload: ServiciosSalud, db: Session = Depends(get_db)):
    obj = servicios_crud.update(db, servicio_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    return obj

@router.delete("/{servicio_id}")
def delete_servicio(servicio_id: int, db: Session = Depends(get_db)):
    ok = servicios_crud.delete(db, servicio_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    return {"deleted": True}
