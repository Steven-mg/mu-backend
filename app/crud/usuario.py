from sqlalchemy.orm import Session
from ..models.usuario import Usuario as UsuarioModel
from ..schemas.usuario import UsuarioCreate, UsuarioUpdate

def get(db: Session, usuario_id: int):
    return db.query(UsuarioModel).filter(UsuarioModel.id == usuario_id).first()

def get_by_correo(db: Session, correo: str):
    return db.query(UsuarioModel).filter(UsuarioModel.correo == correo).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(UsuarioModel).offset(skip).limit(limit).all()

def create(db: Session, data: UsuarioCreate):
    obj = UsuarioModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, usuario_id: int, data: UsuarioUpdate):
    obj = get(db, usuario_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, usuario_id: int):
    obj = get(db, usuario_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
