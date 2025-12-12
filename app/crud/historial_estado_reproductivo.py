from sqlalchemy.orm import Session
from ..models.historial_estado_reproductivo import HistorialEstadoReproductivo as HistorialModel
from ..schemas.historial_estado_reproductivo import HistorialEstadoReproductivo as HistorialSchema, HistorialEstadoReproductivoBase

def get(db: Session, historial_id: int):
    return db.query(HistorialModel).filter(HistorialModel.id_historial_reprod == historial_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(HistorialModel).offset(skip).limit(limit).all()

def create(db: Session, data: HistorialEstadoReproductivoBase):
    obj = HistorialModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, historial_id: int, data: HistorialSchema):
    obj = get(db, historial_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, historial_id: int):
    obj = get(db, historial_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
