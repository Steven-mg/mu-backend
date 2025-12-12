from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.rotacion_potrero import RotacionPotrero, RotacionPotreroBase
from ..crud import rotacion_potrero as rot_crud

router = APIRouter(prefix="/rotaciones-potreros", tags=["rotaciones-potreros"])

@router.get("/", response_model=list[RotacionPotrero])
def list_rotaciones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return rot_crud.list(db, skip=skip, limit=limit)

@router.get("/{rotacion_id}", response_model=RotacionPotrero)
def get_rotacion(rotacion_id: int, db: Session = Depends(get_db)):
    obj = rot_crud.get(db, rotacion_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Rotación no encontrada")
    return obj

@router.post("/", response_model=RotacionPotrero)
def create_rotacion(payload: RotacionPotreroBase, db: Session = Depends(get_db)):
    return rot_crud.create(db, payload)

@router.put("/{rotacion_id}", response_model=RotacionPotrero)
def update_rotacion(rotacion_id: int, payload: RotacionPotrero, db: Session = Depends(get_db)):
    obj = rot_crud.update(db, rotacion_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Rotación no encontrada")
    return obj

@router.delete("/{rotacion_id}")
def delete_rotacion(rotacion_id: int, db: Session = Depends(get_db)):
    ok = rot_crud.delete(db, rotacion_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Rotación no encontrada")
    return {"deleted": True}
