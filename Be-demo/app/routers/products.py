from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db
from ..models import Product
from ..schemas import ProductIn, ProductOut

router = APIRouter(prefix="/products", tags=["products"])

@router.get("", response_model=dict)
def list_products(q: Optional[str] = Query(default=None), db: Session = Depends(get_db)):
    query = db.query(Product)
    if q:
        like = f"%{q}%"
        query = query.filter((Product.name.ilike(like)) | (Product.brand.ilike(like)))
    items = query.order_by(Product.id.desc()).all()
    return {"items": [ProductOut.model_validate(i, from_attributes=True) for i in items]}
