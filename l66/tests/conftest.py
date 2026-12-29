import os

import psycopg
import pytest

from shop import db


@pytest.fixture(scope="session")
def dsn():
    """A real PostgreSQL: CI's service container, or Testcontainers."""
    if url := os.environ.get("DATABASE_URL"):
        yield url
        return
    from testcontainers.community.postgres import PostgresContainer

    with PostgresContainer("postgres:18-alpine", driver=None) as pg:
        yield pg.get_connection_url()


@pytest.fixture
def conn(dsn):
    with psycopg.connect(dsn) as c:
        db.migrate(c)
        c.execute("TRUNCATE items")
        c.commit()
        yield c
