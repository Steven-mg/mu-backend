from sqlalchemy.orm import Session
from ..models.tipo_servicio_sexual import TipoServicioSexual as TipoModel
from ..schemas.tipo_servicio_sexual import TipoServicioSexual as TipoSchema, TipoServicioSexualBase

def get(db: Session, tipo_id: int):
    return db.query(TipoModel).filter(TipoModel.id_servicio == tipo_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(TipoModel).offset(skip).limit(limit).all()

def create(db: Session, data: TipoServicioSexualBase):
    obj = TipoModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, tipo_id: int, data: TipoSchema):
    obj = get(db, tipo_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, tipo_id: int):
    obj = get(db, tipo_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
