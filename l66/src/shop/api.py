import os

import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from shop import db

app = FastAPI()
VERSION = os.environ.get("APP_VERSION", "dev")


def conn() -> psycopg.Connection:
    return psycopg.connect(os.environ["DATABASE_URL"])


class Reservation(BaseModel):
    qty: int


@app.get("/health")
def health():
    with conn() as c:
        c.execute("SELECT 1")
    return {"status": "ok", "version": VERSION}


@app.get("/items/{sku}")
def read_item(sku: str):
    with conn() as c:
        item = db.get_item(c, sku)
    if item is None:
        raise HTTPException(404, "no such item")
    return item


@app.post("/items/{sku}/reserve")
def reserve(sku: str, body: Reservation):
    with conn() as c:
        if db.get_item(c, sku) is None:
            raise HTTPException(404, "no such item")
        try:
            left = db.reserve(c, sku, body.qty)
        except db.OutOfStock:
            raise HTTPException(409, "insufficient stock")
    return {"sku": sku, "stock": left}
