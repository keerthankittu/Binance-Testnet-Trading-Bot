from binance.exceptions import BinanceAPIException, BinanceOrderException
from .logging_config import logger
from .client import get_client

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    client = get_client()

    order_params = {
        'symbol': symbol.upper(),
        'side': side.upper(),
        'type': order_type.upper(),
        'quantity': quantity
    }


    if order_type.upper() == 'LIMIT':
        order_params['timeInForce'] = 'GTC' 
        order_params['price'] = price
    elif order_type.upper() == 'STOP_MARKET':
        order_params['stopPrice'] = price
        order_params['closePosition'] = False 

    logger.info(f"Sending order request: {order_params}")

    try:
        response = client.futures_create_order(**order_params)
        
        logger.info(f"Order successful: ID {response.get('orderId')}, Status: {response.get('status')}")
        return response
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: Status {e.status_code} - {e.message}")
        raise
    except BinanceOrderException as e:
        logger.error(f"Binance Order Exception: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise