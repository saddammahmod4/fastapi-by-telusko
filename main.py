from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from config import SessionLocal, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Adjust this to your frontend's URL
    allow_methods=["*"],
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to fastapi"

# Initial product data to insert into the database
products = [
    Product(id=1, name="Phone", description="Description 1", price=499.99, quantity=10),
    Product(id=2, name="Laptop", description="Description 2", price=999.99, quantity=5),
    Product(id=3, name="Pen", description="Description 3", price=1.50, quantity=100),
    Product(id=4, name="Table", description="Description 4", price=149.99, quantity=8)
]

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Initialize the database with sample products for seed data
def init_db():
    # Create a database session
    db = SessionLocal()

    # Check if the products table is empty before inserting seed data
    count = db.query(database_models.Product).count()

    # If the products table is empty, insert the seed data
    if count == 0:
        # Add each product to the database session
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        # Save all products to the database
        db.commit()


# Run database initialization for seed data
init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if product:
        return product
    return "Product not found."

@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        for key, value in product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        return "Product updated successfully"
    return "Product not found"

@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    return "Product not found"