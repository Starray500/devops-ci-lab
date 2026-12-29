"""Storefront side: what we need from the inventory API."""

from pathlib import Path

import pytest
from pact import Pact, match

from shop.client import InventoryClient

PACTS = Path(__file__).parent / "pacts"
pytestmark = pytest.mark.contract


@pytest.fixture
def pact():
    p = Pact("storefront", "inventory").with_specification("V4")
    yield p
    p.write_file(PACTS)  # merges into the existing file


def test_get_existing_item(pact):
    (
        pact.upon_receiving("a request for an existing item")
        .given("item ABC-1 exists")
        .with_request("GET", "/items/ABC-1")
        .will_respond_with(200)
        .with_body(
            {
                "sku": "ABC-1",
                "name": match.str("Mug"),
                "stock": match.int(5),
            },
            content_type="application/json",
        )
    )
    with pact.serve() as srv:
        item = InventoryClient(str(srv.url)).get_item("ABC-1")
    assert item.stock == 5


def test_get_missing_item(pact):
    (
        pact.upon_receiving("a request for a missing item")
        .given("no items exist")
        .with_request("GET", "/items/NOPE-9")
        .will_respond_with(404)
    )
    with pact.serve() as srv:
        assert InventoryClient(str(srv.url)).get_item("NOPE-9") is None


def test_reserve_takes_stock(pact):
    (
        pact.upon_receiving("a reservation of 2 units")
        .given("item ABC-1 exists")
        .with_request("POST", "/items/ABC-1/reserve")
        .with_body({"qty": 2}, content_type="application/json")
        .will_respond_with(200)
        .with_body(
            {"sku": "ABC-1", "stock": match.int(3)},
            content_type="application/json",
        )
    )
    with pact.serve() as srv:
        left = InventoryClient(str(srv.url)).reserve("ABC-1", 2)
    assert left == 3
