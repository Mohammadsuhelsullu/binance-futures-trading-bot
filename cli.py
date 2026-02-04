import argparse
from bot.logging_config import setup_logging
from bot.validators import validate_order_input
from bot.client import get_testnet_client
from bot.orders import place_futures_order

def main():
    setup_logging()
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot CLI")
    parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", default="MARKET", choices=["MARKET", "LIMIT"])
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float, help="Price for LIMIT orders")

    args = parser.parse_args()

    # 1. Validate
    validate_order_input(args.symbol, args.side, args.type, args.qty)

    # 2. Connect
    client = get_testnet_client()

    # 3. Execute
    place_futures_order(client, args.symbol, args.side, args.type, args.qty, args.price)

if __name__ == "__main__":
    main()