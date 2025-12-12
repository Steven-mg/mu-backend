from sqlalchemy.orm import Session
from ..models.registro_peso import RegistroPeso as RegistroModel
from ..schemas.registro_peso import RegistroPeso as RegistroSchema, RegistroPesoBase

def get(db: Session, registro_id: int):
    return db.query(RegistroModel).filter(RegistroModel.id_registro == registro_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(RegistroModel).offset(skip).limit(limit).all()

def create(db: Session, data: RegistroPesoBase):
    obj = RegistroModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, registro_id: int, data: RegistroSchema):
    obj = get(db, registro_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, registro_id: int):
    obj = get(db, registro_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
