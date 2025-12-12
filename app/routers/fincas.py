from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.finca import Finca, FincaBase
from ..crud import finca as finca_crud

router = APIRouter(prefix="/fincas", tags=["fincas"])

@router.get("/", response_model=list[Finca])
def list_fincas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return finca_crud.list(db, skip=skip, limit=limit)

@router.get("/{finca_id}", response_model=Finca)
def get_finca(finca_id: int, db: Session = Depends(get_db)):
    obj = finca_crud.get(db, finca_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Finca no encontrada")
    return obj

@router.post("/", response_model=Finca)
def create_finca(payload: FincaBase, db: Session = Depends(get_db)):
    return finca_crud.create(db, payload)

@router.put("/{finca_id}", response_model=Finca)
def update_finca(finca_id: int, payload: Finca, db: Session = Depends(get_db)):
    obj = finca_crud.update(db, finca_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Finca no encontrada")
    return obj

@router.delete("/{finca_id}")
def delete_finca(finca_id: int, db: Session = Depends(get_db)):
    ok = finca_crud.delete(db, finca_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Finca no encontrada")
    return {"deleted": True}
