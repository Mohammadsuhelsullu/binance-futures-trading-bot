import os
from binance.client import Client
from dotenv import load_dotenv

# 1. Load your keys from the .env file
load_dotenv()
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

def run_test_trade():
    try:
        # 2. Connect to Binance Testnet
        client = Client(API_KEY, API_SECRET, testnet=True)
        
        # 3. Check Account Balance (To see if it's working)
        balance = client.futures_account_balance()
        usdt_balance = next(item for item in balance if item['asset'] == 'USDT')
        print(f"Connected! USDT Balance: {usdt_balance['balance']}")

        # 4. Place a tiny Market Buy Order
        print("Placing test order...")
        order = client.futures_create_order(
            symbol='BTCUSDT',
            side='BUY',
            type='MARKET',
            quantity=0.001
        )
        print(f"SUCCESS! Order ID: {order['orderId']}")

    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    if not API_KEY or not API_SECRET:
        print("ERROR: API keys not found in .env file!")
    else:
        run_test_trade()