from sqlalchemy.orm import Session
from ..models.productos import Productos as ProductoModel
from ..schemas.productos import Producto as ProductoSchema, ProductoBase

def get(db: Session, producto_id: int):
    return db.query(ProductoModel).filter(ProductoModel.id_producto == producto_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ProductoModel).offset(skip).limit(limit).all()

def create(db: Session, data: ProductoBase):
    obj = ProductoModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, producto_id: int, data: ProductoSchema):
    obj = get(db, producto_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, producto_id: int):
    obj = get(db, producto_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
