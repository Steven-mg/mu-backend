from sqlalchemy.orm import Session
from ..models.servicios_sexuales import ServiciosSexuales as ServicioModel
from ..schemas.servicios_sexuales import ServiciosSexuales as ServicioSchema, ServiciosSexualesBase

def get(db: Session, servicio_id: int):
    return db.query(ServicioModel).filter(ServicioModel.id_servicio == servicio_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ServicioModel).offset(skip).limit(limit).all()

def create(db: Session, data: ServiciosSexualesBase):
    obj = ServicioModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, servicio_id: int, data: ServicioSchema):
    obj = get(db, servicio_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, servicio_id: int):
    obj = get(db, servicio_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
