from pickle import FALSE
from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import user
from ..models import models
from ..schemas import schemas
from ..security.security import get_password_hash

# operciones de usuarios

def get_user_by_email(db: Session, email:str):
#    ""busca un usuario por su email""
    return db.query(models, User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    #crea un nuevo ususario y hashea la contraseña
    hased_pasword = get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password= hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

    #operaciones de productos (crud)

def get_products(db: Session, skip:int = 0, limit: int = 100):
    #obtiene una lista de productos
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_user_product(db:session, product: schemas.ProductCreate, user_id: int):
    """Crea un producto asociado a un usuario."""
    db_product = models.Product(**product.dict(), owner_id=user_id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db: Session, product_id:int):
    """Obtiene un producto por su ID."""
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def update_product(db: Session, product_id:int, Product:schemas.productUpdate):
    """Actualiza un producto por su ID."""
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if db_product:
        update_data = product.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
        return db_product

def delete_product(db: Session, product_id:int):
    """Elimina un producto por su ID."""
    db_product = get_product(db, product_id)
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False
