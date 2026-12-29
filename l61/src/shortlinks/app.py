"""The HTTP API."""

import os
import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

from shortlinks.codes import is_valid_url, make_code

app = FastAPI()


class NewLink(BaseModel):
    url: str


def db() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ.get("SHORTLINKS_DB", "links.db"))
    conn.execute(
        "CREATE TABLE IF NOT EXISTS links"
        " (code TEXT PRIMARY KEY, url TEXT)"
    )
    return conn


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {
        "status": "ok",
        "version": os.environ.get("APP_VERSION", "dev"),
    }


@app.post("/links", status_code=201)
def create(link: NewLink) -> dict[str, str]:
    if not is_valid_url(link.url):
        raise HTTPException(422, "url must be an absolute http(s) URL")
    code = make_code(link.url)
    with db() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO links VALUES (?, ?)",
            (code, link.url),
        )
    return {"code": code}


@app.get("/{code}")
def follow(code: str) -> RedirectResponse:
    with db() as conn:
        row = conn.execute(
            "SELECT url FROM links WHERE code = ?", (code,)
        ).fetchone()
    if row is None:
        raise HTTPException(404, "no such link")
    return RedirectResponse(row[0], status_code=307)
