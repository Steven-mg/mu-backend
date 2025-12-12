from sqlalchemy.orm import Session
from ..models.animal import Animal as AnimalModel
from ..schemas.animal import Animal as AnimalSchema, AnimalCreate, AnimalUpdate

def get(db: Session, animal_id: int):
    return db.query(AnimalModel).filter(AnimalModel.id_animal == animal_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(AnimalModel).offset(skip).limit(limit).all()

def create(db: Session, data: AnimalCreate):
    obj = AnimalModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, animal_id: int, data: AnimalUpdate):
    obj = get(db, animal_id)
    if not obj:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for k, v in update_data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, animal_id: int):
    obj = get(db, animal_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
