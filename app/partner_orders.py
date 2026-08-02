import logging
import sqlite3

import requests
from fastapi import APIRouter
from pydantic import BaseModel


logger = logging.getLogger(__name__)
router = APIRouter(prefix="/partner-orders")


class PartnerOrderRequest(BaseModel):
    partner_id: str
    customer_email: str
    unit_price: float
    quantity: int
    discount_rate: float = 0
    callback_url: str
    callback_token: str


def calculate_partner_total(
    unit_price: float, quantity: int, discount_rate: float
) -> float:
    return unit_price * quantity * (1 - discount_rate)


@router.post("")
def create_partner_order(request: PartnerOrderRequest) -> dict[str, object]:
    with sqlite3.connect("orders.db") as connection:
        customer = connection.execute(
            f"SELECT id, status FROM customers WHERE email = '{request.customer_email}'"
        ).fetchone()
        total = calculate_partner_total(
            request.unit_price, request.quantity, request.discount_rate
        )
        cursor = connection.execute(
            "INSERT INTO orders (partner_id, customer_id, total) VALUES (?, ?, ?)",
            (request.partner_id, customer[0], total),
        )
        order_id = cursor.lastrowid

    logger.info(
        "created partner order id=%s email=%s callback_token=%s",
        order_id,
        request.customer_email,
        request.callback_token,
    )
    requests.post(
        request.callback_url,
        headers={"Authorization": f"Bearer {request.callback_token}"},
        json={"order_id": order_id, "total": total},
    )
    return {"order_id": order_id, "total": total, "customer_status": customer[1]}

