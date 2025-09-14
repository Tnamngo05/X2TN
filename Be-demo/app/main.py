from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine, SessionLocal
from .models import User, Product
from .deps import get_password_hash
from .routers import auth, products, admin, orders, contact

app = FastAPI(title="X2TN Perfume API")

origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# Seed admin and sample products if empty
def seed():
    db = SessionLocal()
    try:
        if not db.query(User).filter(User.username=="admin").first():
            u = User(username="admin", hashed_password=get_password_hash("admin123"), is_admin=True)
            db.add(u)
            db.commit()
        if db.query(Product).count() == 0:
            demo = [
                Product(name="Dior Sauvage EDP 100ml", brand="Dior", price=3200000, image_url="https://images.unsplash.com/photo-1541643600914-78b084683601?q=80&w=800&auto=format&fit=crop"), # Mẫu
                Product(name="Chanel Bleu de Chanel 100ml", brand="Chanel", price=3800000),
                Product(name="YSL Y Eau de Parfum 100ml", brand="YSL", price=3500000),
                Product(name="Tom Ford Noir 100ml", brand="Tom Ford", price=4200000),
            ]
            for p in demo:
                db.add(p)
            db.commit()
    finally:
        db.close()
seed()

# Routers
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(admin.router)
app.include_router(orders.router)
app.include_router(contact.router)

@app.get("/")
def root():
    return {"ok": True, "name": app.title}
