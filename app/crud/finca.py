from sqlalchemy.orm import Session
from ..models.finca import Finca as FincaModel
from ..schemas.finca import Finca as FincaSchema, FincaBase

def get(db: Session, finca_id: int):
    return db.query(FincaModel).filter(FincaModel.id_finca == finca_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(FincaModel).offset(skip).limit(limit).all()

def create(db: Session, data: FincaBase):
    obj = FincaModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, finca_id: int, data: FincaSchema):
    obj = get(db, finca_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, finca_id: int):
    obj = get(db, finca_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
