from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.grupo_animal import GrupoAnimal, GrupoAnimalBase
from ..crud import grupo_animal as grupo_crud

router = APIRouter(prefix="/grupos-animales", tags=["grupos-animales"])

@router.get("/", response_model=list[GrupoAnimal])
def list_grupos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return grupo_crud.list(db, skip=skip, limit=limit)

@router.get("/{grupo_id}", response_model=GrupoAnimal)
def get_grupo(grupo_id: int, db: Session = Depends(get_db)):
    obj = grupo_crud.get(db, grupo_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Grupo no encontrado")
    return obj

@router.post("/", response_model=GrupoAnimal)
def create_grupo(payload: GrupoAnimalBase, db: Session = Depends(get_db)):
    return grupo_crud.create(db, payload)

@router.put("/{grupo_id}", response_model=GrupoAnimal)
def update_grupo(grupo_id: int, payload: GrupoAnimal, db: Session = Depends(get_db)):
    obj = grupo_crud.update(db, grupo_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Grupo no encontrado")
    return obj

@router.delete("/{grupo_id}")
def delete_grupo(grupo_id: int, db: Session = Depends(get_db)):
    ok = grupo_crud.delete(db, grupo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Grupo no encontrado")
    return {"deleted": True}
