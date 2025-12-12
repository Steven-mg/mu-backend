from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.reporte import Reporte, ReporteBase
from ..crud import reporte as reporte_crud

router = APIRouter(prefix="/reportes", tags=["reportes"])

@router.get("/", response_model=list[Reporte])
def list_reportes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return reporte_crud.list(db, skip=skip, limit=limit)

@router.get("/{reporte_id}", response_model=Reporte)
def get_reporte(reporte_id: int, db: Session = Depends(get_db)):
    obj = reporte_crud.get(db, reporte_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return obj

@router.post("/", response_model=Reporte)
def create_reporte(payload: ReporteBase, db: Session = Depends(get_db)):
    return reporte_crud.create(db, payload)

@router.put("/{reporte_id}", response_model=Reporte)
def update_reporte(reporte_id: int, payload: Reporte, db: Session = Depends(get_db)):
    obj = reporte_crud.update(db, reporte_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return obj

@router.delete("/{reporte_id}")
def delete_reporte(reporte_id: int, db: Session = Depends(get_db)):
    ok = reporte_crud.delete(db, reporte_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return {"deleted": True}
