from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(title="Mini Prices API")

# our "database": a dictionary in memory (lost when the server restarts)
PRICES = {"rice": 500, "oil": 1200, "sugar": 700}


class Product(BaseModel):          # what the client must send to create a product
    """Body of POST /prices: the product to create."""
    name: str
    price: int


class NewPrice(BaseModel):         # what the client must send to change a price
    """Body of PUT /prices/{name}: the new price."""
    price: int


@app.get("/prices")                # READ all (with an optional query parameter)
def list_prices(max_price: int | None = None):
    """List all the prices. With ?max_price=800, only the products priced 800 or less."""
    if max_price is None:
        return PRICES
    return {name: p for name, p in PRICES.items() if p <= max_price}


@app.get("/prices/{name}")         # READ one ({name} is a path parameter)
def get_price(name: str):
    """Get the price of one product. Answers 404 if the product does not exist."""
    if name not in PRICES:
        raise HTTPException(status_code=404, detail="product not found")
    return {"name": name, "price": PRICES[name]}


@app.post("/prices", status_code=201)          # CREATE
def add_product(product: Product):
    """Create a product from the JSON body. Answers 201, or 409 if it already exists."""
    if product.name in PRICES:
        raise HTTPException(status_code=409, detail="product already exists")
    PRICES[product.name] = product.price
    return product


@app.put("/prices/{name}")                     # UPDATE
def change_price(name: str, new: NewPrice):
    """Change the price of an existing product. Answers 404 if it does not exist."""
    if name not in PRICES:
        raise HTTPException(status_code=404, detail="product not found")
    PRICES[name] = new.price
    return {"name": name, "price": new.price}


@app.delete("/prices/{name}", status_code=204) # DELETE
def delete_product(name: str):
    """Delete a product. Answers 204 with no content, or 404 if it does not exist."""
    if name not in PRICES:
        raise HTTPException(status_code=404, detail="product not found")
    del PRICES[name]


@app.get("/search")                            # query parameters with types
def search(max_price: int = 1000, limit: int = 10):
    """Search the products priced max_price or less, and return at most limit of them."""
    items = [name for name, p in PRICES.items() if p <= max_price]
    return {"count": len(items[:limit]), "items": items[:limit]}


calls = {"n": 0}


@app.get("/limited")                           # simulates a rate limit
def limited(response: Response):
    """Simulate a rate limit: every 3rd call is refused with a 429 and Retry-After: 2."""
    calls["n"] += 1
    if calls["n"] % 3 == 0:                    # every 3rd call is refused
        response.status_code = 429
        response.headers["Retry-After"] = "2"
        return {"error": "slow down"}
    return {"ok": True}
