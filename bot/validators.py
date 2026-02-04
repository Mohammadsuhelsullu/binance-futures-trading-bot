def validate_order_input(symbol, side, order_type, quantity):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must be a USDT pair (e.g., BTCUSDT)")
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("This bot currently supports MARKET and LIMIT only")
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than zero")
    return True