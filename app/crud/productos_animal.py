from sqlalchemy.orm import Session
from ..models.productos_animal import ProductosAnimal as ProdAnimalModel
from ..schemas.productos_animal import ProductosAnimal as ProdAnimalSchema, ProductosAnimalBase

def get(db: Session, produccion_id: int):
    return db.query(ProdAnimalModel).filter(ProdAnimalModel.id_produccion == produccion_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ProdAnimalModel).offset(skip).limit(limit).all()

def create(db: Session, data: ProductosAnimalBase):
    obj = ProdAnimalModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, produccion_id: int, data: ProdAnimalSchema):
    obj = get(db, produccion_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, produccion_id: int):
    obj = get(db, produccion_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
