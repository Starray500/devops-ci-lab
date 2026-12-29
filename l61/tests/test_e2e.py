"""Start the real server and drive it over HTTP."""

import os
import socket
import subprocess
import sys
import time
from collections.abc import Iterator
from pathlib import Path

import httpx
import pytest

pytestmark = pytest.mark.slow


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


@pytest.fixture(scope="module")
def base_url(tmp_path_factory: pytest.TempPathFactory) -> Iterator[str]:
    port = free_port()
    env = dict(os.environ)
    env["SHORTLINKS_DB"] = str(
        tmp_path_factory.mktemp("e2e") / "e2e.db"
    )
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "shortlinks.app:app",
            "--port",
            str(port),
        ],
        env=env,
        cwd=Path(__file__).parent.parent,
    )
    url = f"http://127.0.0.1:{port}"
    for _ in range(100):
        try:
            httpx.get(f"{url}/healthz")
            break
        except httpx.TransportError:
            time.sleep(0.1)
    yield url
    proc.terminate()
    proc.wait(timeout=10)


def test_many_links(base_url: str) -> None:
    with httpx.Client(base_url=base_url) as http:
        for n in range(1500):
            url = f"https://example.com/page/{n}"
            code = http.post("/links", json={"url": url}).json()["code"]
            r = http.get(f"/{code}", follow_redirects=False)
            assert r.headers["location"] == url
