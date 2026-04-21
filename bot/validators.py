from typing import Optional

VALID_SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT"]
VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_symbol(symbol: str) -> str:
    s = symbol.upper().strip()
    if s not in VALID_SYMBOLS:
        raise ValueError(f"Invalid symbol '{s}'. Supported: {VALID_SYMBOLS}")
    return s

def validate_side(side: str) -> str:
    s = side.upper().strip()
    if s not in VALID_SIDES:
        raise ValueError(f"Invalid side '{s}'. Must be BUY or SELL.")
    return s

def validate_order_type(order_type: str) -> str:
    t = order_type.upper().strip()
    if t not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{t}'. Must be MARKET or LIMIT.")
    return t

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError(f"Quantity must be positive. Got: {quantity}")
    return quantity

def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price is required and must be positive for LIMIT orders.")
    return price