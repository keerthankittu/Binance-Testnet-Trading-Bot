from .logging_config import logger

def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    valid_sides = ['BUY', 'SELL']
    valid_types = ['MARKET', 'LIMIT', 'STOP_MARKET'] # Including our bonus order type!

    if side.upper() not in valid_sides:
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL.")

    if order_type.upper() not in valid_types:
        raise ValueError(f"Invalid order type: {order_type}. Must be MARKET, LIMIT, or STOP_MARKET.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    # LIMIT and STOP_MARKET orders require a price
    if order_type.upper() in ['LIMIT', 'STOP_MARKET'] and (price is None or price <= 0):
        raise ValueError(f"A valid positive price is required for {order_type.upper()} orders.")

    logger.info(f"Input validation passed for {order_type} order of {quantity} {symbol}.")
    return True