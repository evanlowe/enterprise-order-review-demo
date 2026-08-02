from app.partner_orders import calculate_partner_total


def test_calculate_partner_total_applies_discount() -> None:
    assert calculate_partner_total(100.0, 2, 0.1) == 180.0
