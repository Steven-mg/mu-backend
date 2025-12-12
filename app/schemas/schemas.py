from mailbox import Babyl
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime

# esquemas de productos

class ProductBase(BaseModel):
    name: str = Field(..., min_leghth=3, max_length=50)
    description : Optional[str] = field(None, max_length=255)
    price: float = Field(..., gt=0)

class productCreate(ProductBase):
    pass

class productUpdate(ProductBase):
    name: Optional[str] = None
    price: Optionnal[float] = None

class Product(ProductBase):
    id: int
    owner_id: int
    created_at: datetime

    class Config:
        orm_mode = True   #el orm true me permite ller datos directamente de modelos sqlalchemy

# esquemas de autenticacion y usuarios

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool = true
    products: List[Product] = []

class Config:
    orm_mode = True

# esquemas de tokes 

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: optional[str] = None


