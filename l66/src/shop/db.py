import psycopg

SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    sku   text PRIMARY KEY,
    name  text NOT NULL,
    stock integer NOT NULL CHECK (stock >= 0)
)
"""


class OutOfStock(Exception):
    pass


def migrate(conn: psycopg.Connection) -> None:
    conn.execute(SCHEMA)
    conn.commit()


def add_item(conn, sku: str, name: str, stock: int) -> None:
    conn.execute(
        "INSERT INTO items (sku, name, stock) VALUES (%s, %s, %s)",
        (sku, name, stock),
    )
    conn.commit()


def get_item(conn, sku: str) -> dict | None:
    row = conn.execute(
        "SELECT sku, name, stock FROM items WHERE sku = %s", (sku,)
    ).fetchone()
    if row is None:
        return None
    return {"sku": row[0], "name": row[1], "stock": row[2]}


def reserve(conn, sku: str, qty: int) -> int:
    """Take qty from stock in one statement; return what is left."""
    row = conn.execute(
        "UPDATE items SET stock = stock - %s"
        " WHERE sku = %s AND stock >= %s RETURNING stock",
        (qty, sku, qty),
    ).fetchone()
    conn.commit()
    if row is None:
        raise OutOfStock(sku)
    return row[0]
