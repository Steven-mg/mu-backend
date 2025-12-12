from sqlalchemy.orm import Session
from ..models.trabajador import Trabajador as TrabajadorModel
from ..schemas.trabajador import TrabajadorCreate, TrabajadorUpdate

def get(db: Session, trabajador_id: int):
    return db.query(TrabajadorModel).filter(TrabajadorModel.id_trabajador == trabajador_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(TrabajadorModel).offset(skip).limit(limit).all()

def create(db: Session, data: TrabajadorCreate):
    obj = TrabajadorModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, trabajador_id: int, data: TrabajadorUpdate):
    obj = get(db, trabajador_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, trabajador_id: int):
    obj = get(db, trabajador_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
