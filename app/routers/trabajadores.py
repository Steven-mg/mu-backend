from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.trabajador import Trabajador, TrabajadorCreate, TrabajadorUpdate
from ..crud import trabajador as trabajador_crud

router = APIRouter(prefix="/trabajadores", tags=["trabajadores"])

@router.get("/", response_model=list[Trabajador])
def list_trabajadores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return trabajador_crud.list(db, skip=skip, limit=limit)

@router.get("/{trabajador_id}", response_model=Trabajador)
def get_trabajador(trabajador_id: int, db: Session = Depends(get_db)):
    obj = trabajador_crud.get(db, trabajador_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    return obj

@router.post("/", response_model=Trabajador)
def create_trabajador(payload: TrabajadorCreate, db: Session = Depends(get_db)):
    return trabajador_crud.create(db, payload)

@router.put("/{trabajador_id}", response_model=Trabajador)
def update_trabajador(trabajador_id: int, payload: TrabajadorUpdate, db: Session = Depends(get_db)):
    obj = trabajador_crud.update(db, trabajador_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    return obj

@router.delete("/{trabajador_id}")
def delete_trabajador(trabajador_id: int, db: Session = Depends(get_db)):
    ok = trabajador_crud.delete(db, trabajador_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    return {"deleted": True}
