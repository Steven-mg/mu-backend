from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.actividad_reciente import ActividadReciente, ActividadRecienteBase
from ..crud import actividad_reciente as act_crud

router = APIRouter(prefix="/actividades", tags=["actividades"])

@router.get("/", response_model=list[ActividadReciente])
def list_actividades(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return act_crud.list(db, skip=skip, limit=limit)

@router.get("/{actividad_id}", response_model=ActividadReciente)
def get_actividad(actividad_id: int, db: Session = Depends(get_db)):
    obj = act_crud.get(db, actividad_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return obj

@router.post("/", response_model=ActividadReciente)
def create_actividad(payload: ActividadRecienteBase, db: Session = Depends(get_db)):
    return act_crud.create(db, payload)

@router.put("/{actividad_id}", response_model=ActividadReciente)
def update_actividad(actividad_id: int, payload: ActividadReciente, db: Session = Depends(get_db)):
    obj = act_crud.update(db, actividad_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return obj

@router.delete("/{actividad_id}")
def delete_actividad(actividad_id: int, db: Session = Depends(get_db)):
    ok = act_crud.delete(db, actividad_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return {"deleted": True}
