from pydantic import BaseModel, Field
from typing import List, Optional

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    username: str
    password: str

class ProductIn(BaseModel):
    name: str
    brand: str = ""
    price: float = 0.0
    image_url: str = ""

class ProductOut(ProductIn):
    id: int

    class Config:
        from_attributes = True

class OrderItemIn(BaseModel):
    product_id: int
    qty: int = Field(ge=1, default=1)

class OrderIn(BaseModel):
    full_name: str
    phone: str
    address: str
    note: str = ""
    items: List[OrderItemIn]

class OrderOut(BaseModel):
    order_id: int

class ContactIn(BaseModel):
    name: str
    email: str
    message: str
