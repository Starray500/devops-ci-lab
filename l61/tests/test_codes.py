import pytest

from shortlinks.codes import is_valid_url, make_code


def test_code_is_stable() -> None:
    assert make_code("https://example.com") == make_code(
        "https://example.com"
    )


def test_code_length() -> None:
    assert len(make_code("https://example.com", length=9)) == 9


@pytest.mark.parametrize("n", range(200))
def test_codes_differ(n: int) -> None:
    assert make_code(f"https://example.com/{n}") != make_code(
        f"https://example.com/{n + 1}"
    )


@pytest.mark.parametrize(
    ("url", "ok"),
    [
        ("https://example.com/a", True),
        ("http://example.com", True),
        ("ftp://example.com", False),
        ("example.com", False),
        ("https://", False),
        ("javascript:alert(1)", False),
    ],
)
def test_is_valid_url(url: str, ok: bool) -> None:
    assert is_valid_url(url) is ok
