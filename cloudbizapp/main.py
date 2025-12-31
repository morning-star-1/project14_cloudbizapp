from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
import time

app = FastAPI(title="CloudBiz - Orders API")

class Order(BaseModel):
    customer: str
    item: str
    qty: int

DB: Dict[int, dict] = {}
counter = 1

@app.get("/health")
def health():
    return {"status": "ok", "ts": int(time.time())}

@app.get("/")
def root():
    return {"message": "CloudBiz running", "docs": "/docs"}

@app.post("/orders")
def create_order(order: Order):
    global counter
    DB[counter] = order.model_dump()
    counter += 1
    return {"id": counter - 1, "order": order}

@app.get("/orders")
def list_orders():
    return DB
