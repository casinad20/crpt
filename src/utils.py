# Fichier : src/utils.py

import logging

# Configuration des logs
logging.basicConfig(
    filename="logs/bot_logs.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_transaction(tx_hash, action, token_address, amount):
    logging.info(f"{action} - Token: {token_address}, Amount: {amount}, TxHash: {tx_hash}")

def calculate_slippage(amount, slippage_percent):
    return amount * (1 - slippage_percent / 100)

def get_token_price(token_address):
    # Implémentez ici une fonction pour récupérer le prix du token
    # via une API comme CoinGecko ou BSCScan
    return 1.0  # Prix fictif pour l'exemple
