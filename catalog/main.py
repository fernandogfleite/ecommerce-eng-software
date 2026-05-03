from fastapi import FastAPI, HTTPException

app = FastAPI(title="Catalog Service")

products = [
    {"id": 1, "name": "Keyboard", "price": 120.0},
    {"id": 2, "name": "Mouse", "price": 80.0},
    {"id": 3, "name": "Monitor", "price": 900.0},
]


@app.get("/products")
def list_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")
