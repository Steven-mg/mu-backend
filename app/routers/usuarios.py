from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from ..crud import usuario as usuario_crud

router = APIRouter(prefix="/usuarios", tags=["usuarios"])

@router.get("/", response_model=list[Usuario])
def list_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return usuario_crud.list(db, skip=skip, limit=limit)

@router.get("/{usuario_id}", response_model=Usuario)
def get_usuario(usuario_id: int, db: Session = Depends(get_db)):
    obj = usuario_crud.get(db, usuario_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return obj

@router.post("/", response_model=Usuario)
def create_usuario(payload: UsuarioCreate, db: Session = Depends(get_db)):
    return usuario_crud.create(db, payload)

@router.put("/{usuario_id}", response_model=Usuario)
def update_usuario(usuario_id: int, payload: UsuarioUpdate, db: Session = Depends(get_db)):
    obj = usuario_crud.update(db, usuario_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return obj

@router.delete("/{usuario_id}")
def delete_usuario(usuario_id: int, db: Session = Depends(get_db)):
    ok = usuario_crud.delete(db, usuario_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"deleted": True}
