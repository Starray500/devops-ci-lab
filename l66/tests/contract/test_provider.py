"""Inventory side: replay every consumer's expectations."""

import os
import threading
import time
from pathlib import Path

import httpx
import psycopg
import pytest
import uvicorn
from pact import Verifier

from shop import db

PACTS = Path(__file__).parent / "pacts"
PORT = 8661
pytestmark = pytest.mark.contract


@pytest.fixture(scope="module")
def provider(dsn):
    os.environ["DATABASE_URL"] = dsn
    with psycopg.connect(dsn) as c:
        db.migrate(c)
    config = uvicorn.Config("shop.api:app", port=PORT, log_level="error")
    server = uvicorn.Server(config)
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(50):
        try:
            httpx.get(f"http://127.0.0.1:{PORT}/health")
            break
        except httpx.TransportError:
            time.sleep(0.1)
    yield f"http://127.0.0.1:{PORT}"
    server.should_exit = True


def seed(dsn, items):
    with psycopg.connect(dsn) as c:
        c.execute("TRUNCATE items")
        c.commit()
        for sku, name, stock in items:
            db.add_item(c, sku, name, stock)


def test_inventory_honours_its_contracts(provider, dsn):
    states = {
        "item ABC-1 exists": lambda **_: seed(dsn, [("ABC-1", "Mug", 5)]),
        "no items exist": lambda **_: seed(dsn, []),
    }
    verifier = (
        Verifier("inventory", host="127.0.0.1")
        .add_transport(url=provider)
        .add_source(PACTS)
        .state_handler(states, teardown=False)
    )
    verifier.verify()
