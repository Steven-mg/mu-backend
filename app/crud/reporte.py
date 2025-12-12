from sqlalchemy.orm import Session
from ..models.reporte import Reporte as ReporteModel
from ..schemas.reporte import Reporte as ReporteSchema, ReporteBase

def get(db: Session, reporte_id: int):
    return db.query(ReporteModel).filter(ReporteModel.id_reporte == reporte_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ReporteModel).offset(skip).limit(limit).all()

def create(db: Session, data: ReporteBase):
    obj = ReporteModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, reporte_id: int, data: ReporteSchema):
    obj = get(db, reporte_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, reporte_id: int):
    obj = get(db, reporte_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
