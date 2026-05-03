from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Shipping Service")


class ShippingQuoteRequest(BaseModel):
    zip_code: str
    item_count: int = Field(ge=0)


class ShippingQuote(BaseModel):
    zip_code: str
    item_count: int
    price: float
    delivery_days: int


@app.post("/shipping/quote", response_model=ShippingQuote)
def get_quote(request: ShippingQuoteRequest):
    base_price = 10.0
    price = base_price + (request.item_count * 2.0)

    if request.zip_code[:1] in {"7", "8", "9"}:
        price += 5.0

    delivery_days = 3 if price <= 20.0 else 5

    return ShippingQuote(
        zip_code=request.zip_code,
        item_count=request.item_count,
        price=price,
        delivery_days=delivery_days,
    )
