from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.productos_animal import ProductosAnimal, ProductosAnimalBase
from ..crud import productos_animal as pa_crud

router = APIRouter(prefix="/productos-animal", tags=["productos-animal"])

@router.get("/", response_model=list[ProductosAnimal])
def list_prod_animal(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return pa_crud.list(db, skip=skip, limit=limit)

@router.get("/{produccion_id}", response_model=ProductosAnimal)
def get_prod_animal(produccion_id: int, db: Session = Depends(get_db)):
    obj = pa_crud.get(db, produccion_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.post("/", response_model=ProductosAnimal)
def create_prod_animal(payload: ProductosAnimalBase, db: Session = Depends(get_db)):
    return pa_crud.create(db, payload)

@router.put("/{produccion_id}", response_model=ProductosAnimal)
def update_prod_animal(produccion_id: int, payload: ProductosAnimal, db: Session = Depends(get_db)):
    obj = pa_crud.update(db, produccion_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.delete("/{produccion_id}")
def delete_prod_animal(produccion_id: int, db: Session = Depends(get_db)):
    ok = pa_crud.delete(db, produccion_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"deleted": True}
