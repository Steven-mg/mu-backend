from sqlalchemy.orm import Session
from ..models.documento_genetico import DocumentoGenetico as DocumentoModel
from ..schemas.documento_genetico import DocumentoGeneticoBase

def get(db: Session, documento_id: int):
    return db.query(DocumentoModel).filter(DocumentoModel.id_documento == documento_id).first()

def list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(DocumentoModel).offset(skip).limit(limit).all()

def create(db: Session, data: DocumentoGeneticoBase):
    obj = DocumentoModel(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, documento_id: int):
    obj = get(db, documento_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
