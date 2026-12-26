# STEP 5: simulate a rate limit (429). Add the new endpoint to main.py.
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Mini Prices API")

PRICES = {"rice": 500, "oil": 1200, "sugar": 700}

@app.get("/prices")
def list_prices():
    return PRICES

@app.get("/prices/{item}")
def get_price(item: str):
    if item not in PRICES:
        raise HTTPException(status_code=404, detail="item not found")
    return {"item": item, "price": PRICES[item]}


# ---- new in step 3 (also put "from pydantic import BaseModel" at the top of the file) ----
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: int

class NewPrice(BaseModel):
    price: int

@app.post("/prices", status_code=201)
def add_product(product: Product):
    if product.name in PRICES:
        raise HTTPException(409, "exists")
    PRICES[product.name] = product.price
    return product

@app.put("/prices/{name}")
def change_price(name: str, new: NewPrice):
    if name not in PRICES:
        raise HTTPException(404, "not found")
    PRICES[name] = new.price
    return {"name": name, "price": new.price}

@app.delete("/prices/{name}",
            status_code=204)
def delete_product(name: str):
    if name not in PRICES:
        raise HTTPException(404, "not found")
    del PRICES[name]


# ---- new in step 4 ----
@app.get("/search")
def search(max_price: int = 1000, limit: int = 10):
    items = [k for k, v in PRICES.items() if v <= max_price]
    return {"count": len(items[:limit]), "items": items[:limit]}


# ---- new in step 5 ----
from fastapi import Response

calls = {"n": 0}

@app.get("/limited")
def limited(response: Response):
    calls["n"] += 1
    if calls["n"] % 3 == 0:
        response.status_code = 429
        response.headers["Retry-After"] = "2"
        return {"error": "slow down"}
    return {"ok": True}
