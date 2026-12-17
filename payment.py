"""Payment service module calling the deprecated v1 SDK."""

from __future__ import annotations

from fake_sdk import create_payment


def process_order_payment(amount: float) -> bool:
    """Process an order payment in dollars using the payments SDK."""
    amount_cents = int(round(amount * 100))
    result = create_payment(amount_cents=amount_cents, currency="USD")
    return result.get("status") == "ok"
