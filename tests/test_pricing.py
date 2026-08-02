from decimal import Decimal

import pytest

from app.pricing import calculate_total


def test_calculate_total_rounds_to_currency_precision() -> None:
    assert calculate_total(Decimal("12.345"), 2) == Decimal("24.69")


@pytest.mark.parametrize(
    ("unit_price", "quantity"),
    [(Decimal("-1"), 1), (Decimal("1"), 0)],
)
def test_calculate_total_rejects_invalid_values(
    unit_price: Decimal, quantity: int
) -> None:
    with pytest.raises(ValueError):
        calculate_total(unit_price, quantity)

