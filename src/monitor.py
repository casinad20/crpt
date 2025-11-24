# Fichier : src/monitor.py

from utils import get_token_price
from sell import sell_token_optimized
import time

def monitor_price_and_trade(token_address, buy_price, take_profit, stop_loss):
    try:
        while True:
            current_price = get_token_price(token_address)
            if current_price is None:
                time.sleep(10)
                continue

            if current_price >= take_profit:
                sell_token_optimized(token_address, "ALL")
                break

            if current_price <= stop_loss:
                sell_token_optimized(token_address, "ALL")
                break

            time.sleep(10)
    except Exception as e:
        print(f"Erreur lors de la surveillance : {e}")
