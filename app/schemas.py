from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None


class UserResponse(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None



class ProductCreate(BaseModel):
    sku: str
    name: str
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    description: Optional[str] = None


class ProductResponse(BaseModel):
    sku: str
    name: str
    price: float
    stock: int
    description: Optional[str] = None