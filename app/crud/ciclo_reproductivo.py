from sqlalchemy.orm import Session
from ..models.ciclo_reproductivo import CicloReproductivo as CicloModel
from ..schemas.ciclo_reproductivo import CicloReproductivo as CicloSchema, CicloReproductivoBase

def get(db: Session, ciclo_id: int):
    return db.query(CicloModel).filter(CicloModel.id_ciclo == ciclo_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(CicloModel).offset(skip).limit(limit).all()

def create(db: Session, data: CicloReproductivoBase):
    obj = CicloModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, ciclo_id: int, data: CicloSchema):
    obj = get(db, ciclo_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, ciclo_id: int):
    obj = get(db, ciclo_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
