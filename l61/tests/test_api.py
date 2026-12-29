from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from shortlinks.app import app


@pytest.fixture
def client(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> TestClient:
    monkeypatch.setenv("SHORTLINKS_DB", str(tmp_path / "test.db"))
    return TestClient(app)


def test_create_and_follow(client: TestClient) -> None:
    r = client.post("/links", json={"url": "https://example.com/docs"})
    assert r.status_code == 201
    code = r.json()["code"]
    r = client.get(f"/{code}", follow_redirects=False)
    assert r.status_code == 307
    assert r.headers["location"] == "https://example.com/docs"


def test_rejects_bad_url(client: TestClient) -> None:
    r = client.post("/links", json={"url": "ftp://example.com"})
    assert r.status_code == 422


def test_unknown_code(client: TestClient) -> None:
    assert client.get("/nope123").status_code == 404
