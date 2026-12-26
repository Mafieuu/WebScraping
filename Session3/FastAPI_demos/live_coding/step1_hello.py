# STEP 1: your first API. Save it as main.py, then:   python -m uvicorn main:app --reload
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello, my first API"}
