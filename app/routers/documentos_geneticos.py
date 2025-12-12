from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.documento_genetico import DocumentoGenetico, DocumentoGeneticoBase
from ..crud import documento_genetico as doc_crud

router = APIRouter(prefix="/documentos-geneticos", tags=["documentos-geneticos"])

@router.get("/", response_model=list[DocumentoGenetico])
def list_documentos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return doc_crud.list(db, skip=skip, limit=limit)

@router.get("/{documento_id}", response_model=DocumentoGenetico)
def get_documento(documento_id: int, db: Session = Depends(get_db)):
    obj = doc_crud.get(db, documento_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    return obj

@router.post("/", response_model=DocumentoGenetico)
def create_documento(payload: DocumentoGeneticoBase, db: Session = Depends(get_db)):
    return doc_crud.create(db, payload)

@router.delete("/{documento_id}")
def delete_documento(documento_id: int, db: Session = Depends(get_db)):
    ok = doc_crud.delete(db, documento_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    return {"deleted": True}
