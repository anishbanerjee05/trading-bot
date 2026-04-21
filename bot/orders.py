from bot.client import BinanceClient
from bot.validators import (
    validate_symbol, validate_side,
    validate_order_type, validate_quantity, validate_price
)
from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(symbol: str, side: str, order_type: str,
                quantity: float, price: float = None) -> dict:

    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    price = validate_price(price, order_type)

    logger.info(f"Placing {order_type} {side} | {symbol} | Qty: {quantity}"
                + (f" | Price: {price}" if price else ""))

    client = BinanceClient()
    response = client.place_order(symbol, side, order_type, quantity, price)

    logger.info(f"Order placed | OrderId: {response.get('orderId')} | Status: {response.get('status')}")
    return response