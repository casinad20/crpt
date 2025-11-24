# Fichier : src/web3_client.py

from web3 import Web3
from config.settings import NETWORK_URL

web3 = Web3(Web3.HTTPProvider(NETWORK_URL))

if web3.isConnected():
    print("Connexion réussie au réseau.")
else:
    print("Échec de la connexion au réseau.")
