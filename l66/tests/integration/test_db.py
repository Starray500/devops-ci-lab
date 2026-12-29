from concurrent.futures import ThreadPoolExecutor

import psycopg
import pytest

from shop import db

pytestmark = pytest.mark.integration


def test_duplicate_sku_is_rejected(conn):
    db.add_item(conn, "ABC-1", "Mug", 5)
    with pytest.raises(psycopg.errors.UniqueViolation):
        db.add_item(conn, "ABC-1", "Other mug", 1)


def test_stock_cannot_go_negative(conn):
    db.add_item(conn, "ABC-1", "Mug", 1)
    with pytest.raises(db.OutOfStock):
        db.reserve(conn, "ABC-1", 2)
    assert db.get_item(conn, "ABC-1")["stock"] == 1


def test_concurrent_reservations_never_oversell(conn, dsn):
    db.add_item(conn, "ABC-1", "Mug", 10)

    def buy_one(_):
        with psycopg.connect(dsn) as c:
            try:
                db.reserve(c, "ABC-1", 1)
                return True
            except db.OutOfStock:
                return False

    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(buy_one, range(20)))

    assert results.count(True) == 10
    assert db.get_item(conn, "ABC-1")["stock"] == 0
