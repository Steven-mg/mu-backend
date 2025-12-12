from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.raza import Raza
from ..crud import raza as raza_crud

router = APIRouter(prefix="/razas", tags=["razas"])

@router.get("/", response_model=list[Raza])
def list_razas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return raza_crud.list(db, skip=skip, limit=limit)

@router.get("/{raza_id}", response_model=Raza)
def get_raza(raza_id: int, db: Session = Depends(get_db)):
    obj = raza_crud.get(db, raza_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Raza no encontrada")
    return obj

@router.post("/", response_model=Raza)
def create_raza(payload: Raza, db: Session = Depends(get_db)):
    return raza_crud.create(db, payload)

@router.put("/{raza_id}", response_model=Raza)
def update_raza(raza_id: int, payload: Raza, db: Session = Depends(get_db)):
    obj = raza_crud.update(db, raza_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Raza no encontrada")
    return obj

@router.delete("/{raza_id}")
def delete_raza(raza_id: int, db: Session = Depends(get_db)):
    ok = raza_crud.delete(db, raza_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Raza no encontrada")
    return {"deleted": True}
