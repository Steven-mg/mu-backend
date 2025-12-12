from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.ciclo_reproductivo import CicloReproductivo, CicloReproductivoBase
from ..crud import ciclo_reproductivo as ciclo_crud

router = APIRouter(prefix="/ciclos-reproductivos", tags=["ciclos-reproductivos"])

@router.get("/", response_model=list[CicloReproductivo])
def list_ciclos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return ciclo_crud.list(db, skip=skip, limit=limit)

@router.get("/{ciclo_id}", response_model=CicloReproductivo)
def get_ciclo(ciclo_id: int, db: Session = Depends(get_db)):
    obj = ciclo_crud.get(db, ciclo_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Ciclo no encontrado")
    return obj

@router.post("/", response_model=CicloReproductivo)
def create_ciclo(payload: CicloReproductivoBase, db: Session = Depends(get_db)):
    return ciclo_crud.create(db, payload)

@router.put("/{ciclo_id}", response_model=CicloReproductivo)
def update_ciclo(ciclo_id: int, payload: CicloReproductivo, db: Session = Depends(get_db)):
    obj = ciclo_crud.update(db, ciclo_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Ciclo no encontrado")
    return obj

@router.delete("/{ciclo_id}")
def delete_ciclo(ciclo_id: int, db: Session = Depends(get_db)):
    ok = ciclo_crud.delete(db, ciclo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Ciclo no encontrado")
    return {"deleted": True}
