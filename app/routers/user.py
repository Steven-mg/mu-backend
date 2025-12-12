from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from ..db.database import get_db
from ..security.security import verify_password, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES, get_password_hash, get_current_user
from ..models.usuario import Usuario as UsuarioModel
from ..schemas.usuario import Usuario as UsuarioSchema, UsuarioCreate
from ..crud import usuario as usuario_crud

router = APIRouter(
    prefix="/users",
    tags=["users & auth"],
    responses={404: {"description": "Not found"}},
)

@router.post("/register/", response_model=UsuarioSchema)
def register_user(user: UsuarioCreate, db: Session = Depends(get_db)):
    db_user = usuario_crud.get_by_correo(db, user.correo)
    if db_user:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    if user.contraseña:
        user.contraseña = get_password_hash(user.contraseña)
    return usuario_crud.create(db, user)

@router.post("/token")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = db.query(UsuarioModel).filter(UsuarioModel.correo == form_data.username).first()
    if not db_user or not db_user.contraseña or not verify_password(form_data.password, db_user.contraseña):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": db_user.correo}, expires_delta=access_token_expires)
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me/", response_model=UsuarioSchema)
def read_users_me(current_user: UsuarioModel = Depends(get_current_user)):
    return current_user
