import random
from bot.logging_config import setup_logger

logger = setup_logger()


def place_order(client, symbol, side, order_type, quantity, price=None):
    """
    Mock order execution for test/demo purposes.
    """

    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "price": price,
    }

    logger.info(f"SENT: {params}")

    # Fake response similar to Binance
    response = {
        "orderId": random.randint(100000, 999999),
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": price if price else "MARKET_PRICE",
    }

    logger.info(f"RECEIVED: {response}")

    return response
