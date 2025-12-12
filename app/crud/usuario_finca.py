from sqlalchemy.orm import Session
from ..models.usuario_finca import UsuarioFinca as UFModel
from ..schemas.usuario_finca import UsuarioFinca as UFSchema, UsuarioFincaBase

def get(db: Session, uf_id: int):
    return db.query(UFModel).filter(UFModel.id == uf_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(UFModel).offset(skip).limit(limit).all()

def create(db: Session, data: UsuarioFincaBase):
    obj = UFModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, uf_id: int, data: UFSchema):
    obj = get(db, uf_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, uf_id: int):
    obj = get(db, uf_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
