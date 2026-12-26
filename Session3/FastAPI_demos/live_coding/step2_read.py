# STEP 2: read data (GET). Replace the content of main.py with this.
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
