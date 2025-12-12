from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..crud import crud
from ..schemas import schemas
from ..security import security
from ..db.database import get_db

router = APIRouter(
    prefix="/products",
    tags=["products"],
    responses={404: {"description": "Product not found"}},
)

@router.post("/", response_model=schemas.Product, status_code=status.HTTP_201_CREATED)
def create_product_for_user(
    product: schemas.ProductCreate,
    current_user: schemas.User = Depends(security.get_current_user),
    db: Session = Depends(get_db),
):
    """Crea un nuevo producto. Requiere autenticación."""
    return crud.create_user_product(db=db, product=product, user_id=current_user.id)

@router.get("/", response_model=List[schemas.Product])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtiene todos los productos (público)."""
    products = crud.get_products(db, skip=skip, limit=limit)
    return products

@router.get("/{product_id}", response_model=schemas.Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    """Obtiene un producto por ID (público)."""
    db_product = crud.get_product(db, product_id=product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_product

@router.put("/{product_id}", response_model=schemas.Product)
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    current_user: schemas.User = Depends(security.get_current_user),
    db: Session = Depends(get_db),
):
    """Actualiza un producto. Requiere autenticación."""
    db_product = crud.get_product(db, product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    if db_product.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="No tienes permiso para actualizar este producto")
    return crud.update_product(db, product_id, product)

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    current_user: schemas.User = Depends(security.get_current_user),
    db: Session = Depends(get_db),
):
    """Elimina un producto. Requiere autenticación."""
    db_product = crud.get_product(db, product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    if db_product.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="No tienes permiso para eliminar este producto")
    crud.delete_product(db, product_id)
    return {"ok": True}
