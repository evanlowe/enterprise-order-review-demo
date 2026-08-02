from decimal import Decimal, ROUND_HALF_UP


MONEY_QUANTUM = Decimal("0.01")


def calculate_total(unit_price: Decimal, quantity: int) -> Decimal:
    if unit_price < 0:
        raise ValueError("unit_price must not be negative")
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    return (unit_price * quantity).quantize(MONEY_QUANTUM, rounding=ROUND_HALF_UP)

