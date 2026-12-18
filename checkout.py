"""Downstream checkout workflow depending on payment.py."""

from __future__ import annotations

from payment import process_order_payment


def calculate_order_total(subtotal: float, tax_rate: float = 0.1) -> float:
    """Calculate total order amount including tax."""
    return round(subtotal * (1 + tax_rate), 2)


def complete_checkout(order_total: float) -> str:
    """Run checkout payment and return a confirmation string."""
    payment_result = process_order_payment(order_total)
    if isinstance(payment_result, dict):
        if payment_result.get("status") == "ok":
            return f"Order confirmed for ${order_total:.2f}"
    elif payment_result is True:
        return f"Order confirmed for ${order_total:.2f}"
    raise RuntimeError(f"Payment failed: unexpected response {payment_result!r}")
