def validate_inputs(symbol, side, order_type, quantity, price, stop_price):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT)")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if order_type in ["LIMIT", "STOP"] and price is None:
        raise ValueError("Price is required for LIMIT and STOP orders")

    if order_type == "STOP" and stop_price is None:
        raise ValueError("Stop price is required for STOP orders")
