import os
from typing import Any, Dict

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Orchestrator Service")

CATALOG_URL = os.getenv("CATALOG_URL", "http://localhost:8001")
CART_URL = os.getenv("CART_URL", "http://localhost:8002")
SHIPPING_URL = os.getenv("SHIPPING_URL", "http://localhost:8003")


class CheckoutRequest(BaseModel):
    cart_id: str
    zip_code: str


def request_json(method: str, url: str, **kwargs) -> Dict[str, Any]:
    try:
        response = requests.request(method, url, timeout=5, **kwargs)

    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail="Service unavailable") from exc

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Resource not found")

    if not response.ok:
        raise HTTPException(status_code=502, detail="Bad response from service")

    try:
        return response.json()

    except ValueError as exc:
        raise HTTPException(
            status_code=502, detail="Invalid JSON from service"
        ) from exc


@app.get("/storefront")
def storefront():
    products = request_json("GET", f"{CATALOG_URL}/products")

    return {"products": products}


@app.post("/checkout")
def checkout(request: CheckoutRequest):
    cart = request_json("GET", f"{CART_URL}/cart/{request.cart_id}")
    items = cart.get("items", [])
    item_count = sum(item.get("quantity", 0) for item in items)

    shipping = request_json(
        "POST",
        f"{SHIPPING_URL}/shipping/quote",
        json={"zip_code": request.zip_code, "item_count": item_count},
    )

    return {
        "cart": cart,
        "shipping": shipping,
        "total_items": item_count,
    }
