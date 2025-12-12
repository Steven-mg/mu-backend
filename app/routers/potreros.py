from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.potrero import Potrero, PotreroBase
from ..crud import potrero as potrero_crud

router = APIRouter(prefix="/potreros", tags=["potreros"])

@router.get("/", response_model=list[Potrero])
def list_potreros(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return potrero_crud.list(db, skip=skip, limit=limit)

@router.get("/{potrero_id}", response_model=Potrero)
def get_potrero(potrero_id: int, db: Session = Depends(get_db)):
    obj = potrero_crud.get(db, potrero_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Potrero no encontrado")
    return obj

@router.post("/", response_model=Potrero)
def create_potrero(payload: PotreroBase, db: Session = Depends(get_db)):
    return potrero_crud.create(db, payload)

@router.put("/{potrero_id}", response_model=Potrero)
def update_potrero(potrero_id: int, payload: Potrero, db: Session = Depends(get_db)):
    obj = potrero_crud.update(db, potrero_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Potrero no encontrado")
    return obj

@router.delete("/{potrero_id}")
def delete_potrero(potrero_id: int, db: Session = Depends(get_db)):
    ok = potrero_crud.delete(db, potrero_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Potrero no encontrado")
    return {"deleted": True}
