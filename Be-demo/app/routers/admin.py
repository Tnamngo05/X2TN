from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from ..database import get_db
from ..models import Product
from ..schemas import ProductIn, ProductOut
from ..deps import get_current_admin
from pydantic import BaseModel

router = APIRouter(prefix="/admin", tags=["admin"])

# GET /admin/products?order_by=id&order=desc
@router.get("/products", response_model=dict)
def admin_list_products(
    order_by: Optional[str] = "id",
    order: Optional[str] = "desc",
    db: Session = Depends(get_db),
    user=Depends(get_current_admin),
):
    # Bảo vệ tên cột: chỉ cho phép một số field hợp lệ
    allowed = {"id": Product.id, "name": Product.name, "brand": Product.brand, "price": Product.price}
    field = allowed.get((order_by or "id").lower(), Product.id)

    q = db.query(Product)
    if (order or "desc").lower() == "asc":
        q = q.order_by(asc(field))
    else:
        q = q.order_by(desc(field))

    items = q.all()
    return {"items": [ProductOut.model_validate(i, from_attributes=True) for i in items]}

# POST /admin/products (tạo mới)
@router.post("/products", response_model=ProductOut, status_code=201)
def admin_create_product(
    payload: ProductIn,
    db: Session = Depends(get_db),
    user=Depends(get_current_admin),
):
    p = Product(**payload.model_dump())
    db.add(p)
    db.commit()
    db.refresh(p)
    return ProductOut.model_validate(p, from_attributes=True)

# PUT /admin/products/{pid} (cập nhật đầy đủ)
@router.put("/products/{pid}", response_model=ProductOut)
def admin_update_product(
    pid: int,
    payload: ProductIn,
    db: Session = Depends(get_db),
    user=Depends(get_current_admin),
):
    p = db.get(Product, pid)
    if not p:
        raise HTTPException(status_code=404, detail="Not found")

    data = payload.model_dump()
    p.name = data["name"]
    p.brand = data.get("brand", "") or ""
    p.price = float(data.get("price") or 0)
    p.image_url = data.get("image_url", "") or ""

    db.commit()
    db.refresh(p)
    return ProductOut.model_validate(p, from_attributes=True)

# PATCH /admin/products/{pid} (cập nhật từng phần - tuỳ chọn)
class ProductPatch(BaseModel):
    name: Optional[str] = None
    brand: Optional[str] = None
    price: Optional[float] = None
    image_url: Optional[str] = None

@router.patch("/products/{pid}", response_model=ProductOut)
def admin_patch_product(
    pid: int,
    payload: ProductPatch,
    db: Session = Depends(get_db),
    user=Depends(get_current_admin),
):
    p = db.get(Product, pid)
    if not p:
        raise HTTPException(status_code=404, detail="Not found")

    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(p, k, v)

    db.commit()
    db.refresh(p)
    return ProductOut.model_validate(p, from_attributes=True)

# DELETE /admin/products/{pid}
@router.delete("/products/{pid}")
def admin_delete_product(
    pid: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_admin),
):
    p = db.get(Product, pid)
    if not p:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(p)
    db.commit()
    return {"ok": True}
