from decimal import ROUND_HALF_EVEN, Decimal


def line_total(price: Decimal, qty: int, discount: int = 0) -> Decimal:
    """Price for one order line, rounded to cents."""
    if qty < 1:
        raise ValueError("qty must be at least 1")
    if not 0 <= discount <= 100:
        raise ValueError("discount must be 0-100")
    total = price * qty * (100 - discount) / 100
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
