import argparse
import os
from bot.client import BinanceFuturesClient
from bot.orders import create_order_params
from bot.validators import validate_inputs
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise EnvironmentError("Set BINANCE_API_KEY and BINANCE_API_SECRET")

    client = BinanceFuturesClient(api_key, api_secret)

    order_params = create_order_params(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    print("\n📌 Order Request Summary")
    print(order_params)

    response = client.place_order(**order_params)

    print("\n✅ Order Placed Successfully")
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Avg Price     : {response.get('avgPrice', 'N/A')}")

if __name__ == "__main__":
    main()

parser.add_argument("--stop_price", type=float, help="Required for STOP orders")
