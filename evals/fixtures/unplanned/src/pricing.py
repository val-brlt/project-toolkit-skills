def total_cents(quantity: int, unit_price: int) -> int:
    """Return a total in cents, with a 10% discount for at least three items."""
    subtotal = quantity * unit_price
    return subtotal - subtotal // 10 if quantity >= 3 else subtotal
