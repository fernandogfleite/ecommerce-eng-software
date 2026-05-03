from typing import Dict, List
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Cart Service")


class CartItem(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class Cart(BaseModel):
    id: str
    items: List[CartItem]


carts: Dict[str, Cart] = {}


@app.post("/cart", response_model=Cart)
def create_cart():
    cart_id = str(uuid4())
    cart = Cart(id=cart_id, items=[])
    carts[cart_id] = cart

    return cart


@app.get("/cart/{cart_id}", response_model=Cart)
def get_cart(cart_id: str):
    cart = carts.get(cart_id)
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    return cart


@app.post("/cart/{cart_id}/items", response_model=Cart)
def add_item(cart_id: str, item: CartItem):
    cart = carts.get(cart_id)

    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    cart.items.append(item)

    return cart
