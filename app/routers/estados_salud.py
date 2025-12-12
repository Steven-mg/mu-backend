from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.estado_salud import EstadoSalud
from ..crud import estado_salud as estado_crud

router = APIRouter(prefix="/estados-salud", tags=["estados-salud"])

@router.get("/", response_model=list[EstadoSalud])
def list_estados(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return estado_crud.list(db, skip=skip, limit=limit)

@router.get("/{estado_id}", response_model=EstadoSalud)
def get_estado(estado_id: int, db: Session = Depends(get_db)):
    obj = estado_crud.get(db, estado_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Estado no encontrado")
    return obj

@router.post("/", response_model=EstadoSalud)
def create_estado(payload: EstadoSalud, db: Session = Depends(get_db)):
    return estado_crud.create(db, payload)

@router.put("/{estado_id}", response_model=EstadoSalud)
def update_estado(estado_id: int, payload: EstadoSalud, db: Session = Depends(get_db)):
    obj = estado_crud.update(db, estado_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Estado no encontrado")
    return obj

@router.delete("/{estado_id}")
def delete_estado(estado_id: int, db: Session = Depends(get_db)):
    ok = estado_crud.delete(db, estado_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Estado no encontrado")
    return {"deleted": True}
