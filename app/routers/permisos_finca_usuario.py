from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..schemas.permiso_finca_usuario import PermisoFincaUsuario, PermisoFincaUsuarioBase
from ..crud import permiso_finca_usuario as permiso_crud

router = APIRouter(prefix="/permisos-finca-usuario", tags=["permisos-finca-usuario"])

@router.get("/", response_model=list[PermisoFincaUsuario])
def list_permisos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return permiso_crud.list(db, skip=skip, limit=limit)

@router.get("/{permiso_id}", response_model=PermisoFincaUsuario)
def get_permiso(permiso_id: int, db: Session = Depends(get_db)):
    obj = permiso_crud.get(db, permiso_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Permiso no encontrado")
    return obj

@router.post("/", response_model=PermisoFincaUsuario)
def create_permiso(payload: PermisoFincaUsuarioBase, db: Session = Depends(get_db)):
    return permiso_crud.create(db, payload)

@router.put("/{permiso_id}", response_model=PermisoFincaUsuario)
def update_permiso(permiso_id: int, payload: PermisoFincaUsuario, db: Session = Depends(get_db)):
    obj = permiso_crud.update(db, permiso_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Permiso no encontrado")
    return obj

@router.delete("/{permiso_id}")
def delete_permiso(permiso_id: int, db: Session = Depends(get_db)):
    ok = permiso_crud.delete(db, permiso_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Permiso no encontrado")
    return {"deleted": True}
