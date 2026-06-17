from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

import database_models
from models import Product
from database import session, engine, get_db
from sqlalchemy.orm import Session

products = [
    Product(id=1, name="Laptop", description="A high performance laptop", price=999, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=499, quantity=20),
    Product(id=3, name="Headphones", description="Noise cancelling headphones", price=199, quantity=15),
    Product(id=4, name="Smartwatch", description="A smartwatch with various features", price=299, quantity=25),
]

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时初始化数据库
    db = session()
    existing = db.query(database_models.Product).first()
    if existing is None:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
    db.close()
    yield

app = FastAPI(lifespan=lifespan)
# 跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "Product Not Found"

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
     return "Product Not Found"

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted"
    else:
        return "Product Not Found"
