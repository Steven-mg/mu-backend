from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.usuario_finca import UsuarioFinca, UsuarioFincaBase
from ..crud import usuario_finca as uf_crud

router = APIRouter(prefix="/usuario-finca", tags=["usuario-finca"])

@router.get("/", response_model=list[UsuarioFinca])
def list_usuario_finca(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return uf_crud.list(db, skip=skip, limit=limit)

@router.get("/{uf_id}", response_model=UsuarioFinca)
def get_usuario_finca(uf_id: int, db: Session = Depends(get_db)):
    obj = uf_crud.get(db, uf_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.post("/", response_model=UsuarioFinca)
def create_usuario_finca(payload: UsuarioFincaBase, db: Session = Depends(get_db)):
    return uf_crud.create(db, payload)

@router.put("/{uf_id}", response_model=UsuarioFinca)
def update_usuario_finca(uf_id: int, payload: UsuarioFinca, db: Session = Depends(get_db)):
    obj = uf_crud.update(db, uf_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return obj

@router.delete("/{uf_id}")
def delete_usuario_finca(uf_id: int, db: Session = Depends(get_db)):
    ok = uf_crud.delete(db, uf_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"deleted": True}
