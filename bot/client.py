import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_testnet_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        raise ConnectionError("API Keys missing in .env file!")
        
    return Client(api_key, api_secret, testnet=True)