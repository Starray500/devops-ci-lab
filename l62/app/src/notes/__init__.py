"""A tiny notes model, enough to lint, test and package."""

from pydantic import BaseModel


class Note(BaseModel):
    title: str
    body: str = ""

    def slug(self) -> str:
        return "-".join(self.title.lower().split())
