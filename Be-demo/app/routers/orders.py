from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Order, OrderItem, Product
from ..schemas import OrderIn, OrderOut

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("", response_model=OrderOut)
def create_order(payload: OrderIn, db: Session = Depends(get_db)):
    # Validate items
    if not payload.items:
        raise HTTPException(status_code=400, detail="No items")
    for it in payload.items:
        if not db.get(Product, it.product_id):
            raise HTTPException(status_code=400, detail=f"Product {it.product_id} not found")

    order = Order(full_name=payload.full_name, phone=payload.phone, address=payload.address, note=payload.note)
    db.add(order)
    db.flush()
    for it in payload.items:
        db.add(OrderItem(order_id=order.id, product_id=it.product_id, qty=it.qty))
    db.commit()
    return {"order_id": order.id}
