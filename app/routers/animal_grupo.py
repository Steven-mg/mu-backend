from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.animal_grupo import AnimalGrupo, AnimalGrupoBase
from ..crud import animal_grupo as ag_crud

router = APIRouter(prefix="/animal-grupo", tags=["animal-grupo"])

@router.get("/", response_model=list[AnimalGrupo])
def list_asignaciones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return ag_crud.list(db, skip=skip, limit=limit)

@router.get("/{ag_id}", response_model=AnimalGrupo)
def get_asignacion(ag_id: int, db: Session = Depends(get_db)):
    obj = ag_crud.get(db, ag_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Asignación no encontrada")
    return obj

@router.post("/", response_model=AnimalGrupo)
def create_asignacion(payload: AnimalGrupoBase, db: Session = Depends(get_db)):
    return ag_crud.create(db, payload)

@router.put("/{ag_id}", response_model=AnimalGrupo)
def update_asignacion(ag_id: int, payload: AnimalGrupo, db: Session = Depends(get_db)):
    obj = ag_crud.update(db, ag_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Asignación no encontrada")
    return obj

@router.delete("/{ag_id}")
def delete_asignacion(ag_id: int, db: Session = Depends(get_db)):
    ok = ag_crud.delete(db, ag_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Asignación no encontrada")
    return {"deleted": True}
