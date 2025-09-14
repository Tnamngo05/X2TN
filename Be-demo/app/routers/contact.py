from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import ContactMessage
from ..schemas import ContactIn

router = APIRouter(prefix="/contact", tags=["contact"])

@router.post("")
def create_contact(payload: ContactIn, db: Session = Depends(get_db)):
    c = ContactMessage(**payload.model_dump())
    db.add(c)
    db.commit()
    return {"ok": True}
