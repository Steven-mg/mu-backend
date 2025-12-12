from sqlalchemy.orm import Session
from ..models.rotacion_potrero import RotacionPotrero as RotacionModel
from ..schemas.rotacion_potrero import RotacionPotrero as RotacionSchema, RotacionPotreroBase

def get(db: Session, rotacion_id: int):
    return db.query(RotacionModel).filter(RotacionModel.id_rotacion == rotacion_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(RotacionModel).offset(skip).limit(limit).all()

def create(db: Session, data: RotacionPotreroBase):
    obj = RotacionModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, rotacion_id: int, data: RotacionSchema):
    obj = get(db, rotacion_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, rotacion_id: int):
    obj = get(db, rotacion_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
