from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.animal import Animal, AnimalCreate, AnimalUpdate
from ..crud import animal as animal_crud

router = APIRouter(prefix="/animales", tags=["animales"])

@router.get("/", response_model=list[Animal])
def list_animales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return animal_crud.list(db, skip=skip, limit=limit)

@router.get("/{animal_id}", response_model=Animal)
def get_animal(animal_id: int, db: Session = Depends(get_db)):
    obj = animal_crud.get(db, animal_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Animal no encontrado")
    return obj

@router.post("/", response_model=Animal)
def create_animal(payload: AnimalCreate, db: Session = Depends(get_db)):
    return animal_crud.create(db, payload)

@router.put("/{animal_id}", response_model=Animal)
def update_animal(animal_id: int, payload: AnimalUpdate, db: Session = Depends(get_db)):
    obj = animal_crud.update(db, animal_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Animal no encontrado")
    return obj

@router.delete("/{animal_id}")
def delete_animal(animal_id: int, db: Session = Depends(get_db)):
    ok = animal_crud.delete(db, animal_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Animal no encontrado")
    return {"deleted": True}
