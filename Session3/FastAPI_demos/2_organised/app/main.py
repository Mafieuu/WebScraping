# Entry point: creates the application and plugs in the routers.
# Run it from the folder that contains app/:   uvicorn app.main:app --reload
from fastapi import FastAPI

from app.routers import prices

app = FastAPI(title="Mini Prices API")
app.include_router(prices.router)
