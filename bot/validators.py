def validate_side(side):
    s = side.upper()
    if s not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return s


def validate_type(order_type):
    t = order_type.upper()
    if t not in ["MARKET", "LIMIT"]:
        raise ValueError("Type must be MARKET or LIMIT")
    return t


def validate_qty(q):
    q = float(q)
    if q <= 0:
        raise ValueError("Quantity must be > 0")
    return q


def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price required for LIMIT order")
        p = float(price)
        if p <= 0:
            raise ValueError("Price must be > 0")
        return p
    return None
