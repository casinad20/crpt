# Fichier : src/main.py

from buy import buy_token_optimized
from sell import sell_token_optimized
from monitor import monitor_price_and_trade
from config.settings import WALLET_ADDRESS

if __name__ == "__main__":
    try:
        # Exemple de token (remplacez par un vrai contrat)
        token_address = "0x123456789abcdef123456789abcdef123456789a"

        # Paramètres d'achat
        amount_in_bnb = 0.1  # Montant à investir en BNB

        # Paramètres de trading
        take_profit = 2.0  # Prix cible pour le take profit (en USD)
        stop_loss = 0.5  # Prix cible pour le stop loss (en USD)

        print("Achat du token...")
        tx_hash = buy_token_optimized(token_address, amount_in_bnb)

        if tx_hash:
            print(f"Achat réussi : {tx_hash}")
            print("Surveillance du prix...")
            monitor_price_and_trade(
                token_address, 
                buy_price=amount_in_bnb, 
                take_profit=take_profit, 
                stop_loss=stop_loss
            )
        else:
            print("Échec de l'achat.")
    except Exception as e:
        print(f"Erreur dans l'exécution principale : {e}")
