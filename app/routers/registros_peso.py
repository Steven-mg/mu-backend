from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.registro_peso import RegistroPeso, RegistroPesoBase
from ..crud import registro_peso as rp_crud

router = APIRouter(prefix="/registros-peso", tags=["registros-peso"])

@router.get("/", response_model=list[RegistroPeso])
def list_registros(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return rp_crud.list(db, skip=skip, limit=limit)

@router.get("/{registro_id}", response_model=RegistroPeso)
def get_registro(registro_id: int, db: Session = Depends(get_db)):
    obj = rp_crud.get(db, registro_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.post("/", response_model=RegistroPeso)
def create_registro(payload: RegistroPesoBase, db: Session = Depends(get_db)):
    return rp_crud.create(db, payload)

@router.put("/{registro_id}", response_model=RegistroPeso)
def update_registro(registro_id: int, payload: RegistroPeso, db: Session = Depends(get_db)):
    obj = rp_crud.update(db, registro_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.delete("/{registro_id}")
def delete_registro(registro_id: int, db: Session = Depends(get_db)):
    ok = rp_crud.delete(db, registro_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"deleted": True}
