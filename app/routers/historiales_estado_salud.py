from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.historial_estado_salud import HistorialEstadoSalud, HistorialEstadoSaludBase
from ..crud import historial_estado_salud as historial_crud

router = APIRouter(prefix="/historial-estado-salud", tags=["historial-estado-salud"])

@router.get("/", response_model=list[HistorialEstadoSalud])
def list_historial(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return historial_crud.list(db, skip=skip, limit=limit)

@router.get("/{historial_id}", response_model=HistorialEstadoSalud)
def get_historial(historial_id: int, db: Session = Depends(get_db)):
    obj = historial_crud.get(db, historial_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.post("/", response_model=HistorialEstadoSalud)
def create_historial(payload: HistorialEstadoSaludBase, db: Session = Depends(get_db)):
    return historial_crud.create(db, payload)

@router.put("/{historial_id}", response_model=HistorialEstadoSalud)
def update_historial(historial_id: int, payload: HistorialEstadoSalud, db: Session = Depends(get_db)):
    obj = historial_crud.update(db, historial_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.delete("/{historial_id}")
def delete_historial(historial_id: int, db: Session = Depends(get_db)):
    ok = historial_crud.delete(db, historial_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"deleted": True}
