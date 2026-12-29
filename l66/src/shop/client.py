"""The storefront's client for the inventory API (the consumer)."""

from dataclasses import dataclass

import httpx


@dataclass
class Item:
    sku: str
    name: str
    stock: int


class InventoryClient:
    def __init__(self, base_url: str):
        self.http = httpx.Client(base_url=base_url, timeout=5)

    def get_item(self, sku: str) -> Item | None:
        r = self.http.get(f"/items/{sku}")
        if r.status_code == 404:
            return None
        r.raise_for_status()
        d = r.json()
        return Item(d["sku"], d["name"], d["stock"])

    def reserve(self, sku: str, qty: int) -> int:
        r = self.http.post(f"/items/{sku}/reserve", json={"qty": qty})
        r.raise_for_status()
        return r.json()["stock"]
