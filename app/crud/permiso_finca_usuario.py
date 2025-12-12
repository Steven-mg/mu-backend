from sqlalchemy.orm import Session
from ..models.permiso_finca_usuario import PermisoFincaUsuario as PermisoModel
from ..schemas.permiso_finca_usuario import PermisoFincaUsuario as PermisoSchema, PermisoFincaUsuarioBase

def get(db: Session, permiso_id: int):
    return db.query(PermisoModel).filter(PermisoModel.id == permiso_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PermisoModel).offset(skip).limit(limit).all()

def create(db: Session, data: PermisoFincaUsuarioBase):
    obj = PermisoModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, permiso_id: int, data: PermisoSchema):
    obj = get(db, permiso_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, permiso_id: int):
    obj = get(db, permiso_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
