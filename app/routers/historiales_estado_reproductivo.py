from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.historial_estado_reproductivo import HistorialEstadoReproductivo, HistorialEstadoReproductivoBase
from ..crud import historial_estado_reproductivo as historial_crud

router = APIRouter(prefix="/historial-estado-reproductivo", tags=["historial-estado-reproductivo"])

@router.get("/", response_model=list[HistorialEstadoReproductivo])
def list_historial(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return historial_crud.list(db, skip=skip, limit=limit)

@router.get("/{historial_id}", response_model=HistorialEstadoReproductivo)
def get_historial(historial_id: int, db: Session = Depends(get_db)):
    obj = historial_crud.get(db, historial_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.post("/", response_model=HistorialEstadoReproductivo)
def create_historial(payload: HistorialEstadoReproductivoBase, db: Session = Depends(get_db)):
    return historial_crud.create(db, payload)

@router.put("/{historial_id}", response_model=HistorialEstadoReproductivo)
def update_historial(historial_id: int, payload: HistorialEstadoReproductivo, db: Session = Depends(get_db)):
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
