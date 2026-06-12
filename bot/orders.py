from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logging
from .validators import validate_order_requirements
import time

logger = setup_logging()

def place_futures_order(
    client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
    stop_price: float = None
):
    validate_order_requirements(order_type, price, stop_price)

    logger.info(f"Preparing {order_type} {side} order for {quantity} {symbol}")

    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    elif order_type.upper() == "STOP_MARKET":
        params["stopPrice"] = stop_price

    logger.debug(f"Request payload: {params}")

    try:
        # Place the order
        response = client.futures_create_order(**params)

        order_id = response["orderId"]

        # Wait briefly so Binance updates the order status
        time.sleep(1)

        # Fetch the latest order details
        order = client.futures_get_order(
            symbol=symbol.upper(),
            orderId=order_id
        )

        status = order.get("status", "UNKNOWN")
        executed_qty = order.get("executedQty", "0")
        avg_price = order.get("avgPrice", "0.0")

        logger.info("Order executed successfully!")
        logger.info(
            f"Details -> "
            f"OrderID: {order_id} | "
            f"Status: {status} | "
            f"Executed: {executed_qty} | "
            f"Avg Price: {avg_price}"
        )

        logger.debug(f"Order Response: {order}")

        return order

    except BinanceAPIException as e:
        logger.error(
            f"Binance API Error (Code {e.status_code}): {e.message}"
        )

    except BinanceRequestException as e:
        logger.error(f"Network Request Error: {e}")

    except Exception as e:
        logger.exception(f"Unexpected Error occurred: {e}")