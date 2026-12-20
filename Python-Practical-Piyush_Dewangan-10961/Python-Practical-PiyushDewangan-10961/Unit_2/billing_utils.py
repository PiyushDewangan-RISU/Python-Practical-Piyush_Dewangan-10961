# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 2
# Question : 2.1 - Modular Retail Inventory & Billing System (helper module)
"""billing_utils.py - helper module for the billing system."""

GST_RATE = 0.18


def line_total(price, qty):
    return price * qty


def tier_discount_rate(subtotal):
    """Tiered discount: 10% >= 5000, 5% >= 2000, 2% >= 1000, else 0."""
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 2000:
        return 0.05
    if subtotal >= 1000:
        return 0.02
    return 0.0


def calc_gst(amount, rate=GST_RATE):
    return amount * rate


def money(value):
    return f"Rs. {value:,.2f}"
