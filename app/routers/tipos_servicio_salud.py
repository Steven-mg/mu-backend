from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.tipo_servicio_salud import TipoServicioSalud, TipoServicioSaludBase
from ..crud import tipo_servicio_salud as tipo_crud

router = APIRouter(prefix="/tipos-servicio-salud", tags=["tipos-servicio-salud"])

@router.get("/", response_model=list[TipoServicioSalud])
def list_tipos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return tipo_crud.list(db, skip=skip, limit=limit)

@router.get("/{tipo_id}", response_model=TipoServicioSalud)
def get_tipo(tipo_id: int, db: Session = Depends(get_db)):
    obj = tipo_crud.get(db, tipo_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Tipo no encontrado")
    return obj

@router.post("/", response_model=TipoServicioSalud)
def create_tipo(payload: TipoServicioSaludBase, db: Session = Depends(get_db)):
    return tipo_crud.create(db, payload)

@router.put("/{tipo_id}", response_model=TipoServicioSalud)
def update_tipo(tipo_id: int, payload: TipoServicioSalud, db: Session = Depends(get_db)):
    obj = tipo_crud.update(db, tipo_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Tipo no encontrado")
    return obj

@router.delete("/{tipo_id}")
def delete_tipo(tipo_id: int, db: Session = Depends(get_db)):
    ok = tipo_crud.delete(db, tipo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Tipo no encontrado")
    return {"deleted": True}
