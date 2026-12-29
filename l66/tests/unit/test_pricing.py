from decimal import Decimal

import pytest

from shop.pricing import line_total


@pytest.mark.parametrize(
    ("price", "qty", "discount", "want"),
    [
        ("9.99", 3, 0, "29.97"),
        ("10.00", 1, 15, "8.50"),
        ("0.05", 1, 50, "0.03"),  # 0.025 rounds half up
        ("19.99", 2, 100, "0.00"),
    ],
)
def test_line_total(price, qty, discount, want):
    assert line_total(Decimal(price), qty, discount) == Decimal(want)


@pytest.mark.parametrize(("qty", "discount"), [(0, 0), (1, 101)])
def test_rejects_bad_input(qty, discount):
    with pytest.raises(ValueError):
        line_total(Decimal("1.00"), qty, discount)
