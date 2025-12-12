from sqlalchemy.orm import Session
from ..models.potrero import Potrero as PotreroModel
from ..schemas.potrero import Potrero as PotreroSchema, PotreroBase

def get(db: Session, potrero_id: int):
    return db.query(PotreroModel).filter(PotreroModel.id_potrero == potrero_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PotreroModel).offset(skip).limit(limit).all()

def create(db: Session, data: PotreroBase):
    obj = PotreroModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, potrero_id: int, data: PotreroSchema):
    obj = get(db, potrero_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, potrero_id: int):
    obj = get(db, potrero_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
