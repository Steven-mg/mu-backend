from sqlalchemy.orm import Session
from ..models.animal_grupo import AnimalGrupo as AGModel
from ..schemas.animal_grupo import AnimalGrupo as AGSchema, AnimalGrupoBase

def get(db: Session, ag_id: int):
    return db.query(AGModel).filter(AGModel.id == ag_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(AGModel).offset(skip).limit(limit).all()

def create(db: Session, data: AnimalGrupoBase):
    obj = AGModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, ag_id: int, data: AGSchema):
    obj = get(db, ag_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, ag_id: int):
    obj = get(db, ag_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
