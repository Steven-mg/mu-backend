from sqlalchemy.orm import Session
from ..models.grupo_animal import GrupoAnimal as GrupoModel
from ..schemas.grupo_animal import GrupoAnimal as GrupoSchema, GrupoAnimalBase

def get(db: Session, grupo_id: int):
    return db.query(GrupoModel).filter(GrupoModel.id_grupo == grupo_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(GrupoModel).offset(skip).limit(limit).all()

def create(db: Session, data: GrupoAnimalBase):
    obj = GrupoModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, grupo_id: int, data: GrupoSchema):
    obj = get(db, grupo_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, grupo_id: int):
    obj = get(db, grupo_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
