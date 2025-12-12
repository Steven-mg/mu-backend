from sqlalchemy.orm import Session
from ..models.estado_salud import EstadoSalud as EstadoModel
from ..schemas.estado_salud import EstadoSalud as EstadoSchema

def get(db: Session, estado_id: int):
    return db.query(EstadoModel).filter(EstadoModel.id_estado_salud == estado_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(EstadoModel).offset(skip).limit(limit).all()

def create(db: Session, data: EstadoSchema):
    obj = EstadoModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, estado_id: int, data: EstadoSchema):
    obj = get(db, estado_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, estado_id: int):
    obj = get(db, estado_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
