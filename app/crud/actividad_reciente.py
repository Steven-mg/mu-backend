from sqlalchemy.orm import Session
from ..models.actividad_reciente import ActividadReciente as ActividadModel
from ..schemas.actividad_reciente import ActividadReciente as ActividadSchema, ActividadRecienteBase

def get(db: Session, actividad_id: int):
    return db.query(ActividadModel).filter(ActividadModel.id_actividad == actividad_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ActividadModel).offset(skip).limit(limit).all()

def create(db: Session, data: ActividadRecienteBase):
    obj = ActividadModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, actividad_id: int, data: ActividadSchema):
    obj = get(db, actividad_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, actividad_id: int):
    obj = get(db, actividad_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
