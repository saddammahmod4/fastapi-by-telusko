from fastapi import FastAPI
from models import Product
from config import SessionLocal, engine
import database_models

app = FastAPI()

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
def get_all_products():
    db = SessionLocal()
    db.query()
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product

    return "product not found."

@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product updated successfully"

    return "Product not found"

@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            products.pop(i)
            return "Product deleted successfully"

    return "Product not found"