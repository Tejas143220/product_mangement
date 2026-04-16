from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware   # ✅ ADD THIS
from sqlalchemy.orm import Session
import models, schemas
from database import engine, get_db
import os

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

# ✅ ADD CORS HERE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if not os.path.exists("static"):
    os.makedirs("static")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse('static/index.html')

@app.get("/categories/")
def get_cats(db: Session = Depends(get_db)):
    return db.query(models.Category).all()

@app.get("/suppliers/")
def get_sups(db: Session = Depends(get_db)):
    return db.query(models.Supplier).all()

@app.get("/products/", response_model=list[schemas.ProductSchema])
def get_prods(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.post("/categories/")
def add_cat(cat: schemas.CategoryCreate, db: Session = Depends(get_db)):
    new_cat = models.Category(name=cat.name)
    db.add(new_cat)
    db.commit()
    return new_cat

@app.post("/suppliers/")
def add_sup(sup: schemas.SupplierCreate, db: Session = Depends(get_db)):
    new_sup = models.Supplier(name=sup.name, contact=sup.contact)
    db.add(new_sup)
    db.commit()
    return new_sup

@app.post("/products/")
def add_prod(prod: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_prod = models.Product(
        name=prod.name,
        cost_price=prod.cost_price,
        selling_price=prod.selling_price,
        category_id=prod.category_id,
        supplier_id=prod.supplier_id
    )
    db.add(db_prod)
    db.commit()
    db.refresh(db_prod)

    db_stock = models.Stock(
        product_id=db_prod.id,
        quantity=prod.initial_stock
    )
    db.add(db_stock)
    db.commit()

    return {"status": "success"}

@app.put("/product/{id}")
def update_product(id: int, prod: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_prod = db.query(models.Product).filter(models.Product.id == id).first()
    
    if not db_prod:
        raise HTTPException(status_code=404, detail="Product not found")

    # Update product fields
    db_prod.name = prod.name
    db_prod.cost_price = prod.cost_price
    db_prod.selling_price = prod.selling_price
    db_prod.category_id = prod.category_id
    db_prod.supplier_id = prod.supplier_id

    # Update stock
    stock = db.query(models.Stock).filter(models.Stock.product_id == id).first()
    if stock:
        stock.quantity = prod.initial_stock

    db.commit()
    return {"status": "updated"}
@app.delete("/product/{id}")
def delete_prod(id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return {"status": "deleted"}