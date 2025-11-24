# Fichier : config/settings.py

# Clé privée de votre portefeuille (NE JAMAIS PARTAGER)
PRIVATE_KEY = "votre_clé_privée"

# Adresse de votre portefeuille
WALLET_ADDRESS = "votre_adresse_wallet"

# Réseau Binance Smart Chain (Mainnet et Testnet)
BSC_MAINNET = "https://bsc-dataseed.binance.org/"
BSC_TESTNET = "https://data-seed-prebsc-1-s1.binance.org:8545/"

# Utiliser le testnet par défaut
USE_TESTNET = True
NETWORK_URL = BSC_TESTNET if USE_TESTNET else BSC_MAINNET

# Contrat PancakeSwap Router
PANCAKE_ROUTER_ADDRESS = "0x9ac64cc6e4415144c455bd8e4837fea55603e5c3" if USE_TESTNET else "0x10ed43c718714eb63d5aa57b78b54704e256024e"

# Adresse WBNB
WBNB_ADDRESS = "0xae13d989dac2f0debff460ac112a837c89baa7cd" if USE_TESTNET else "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"

# Paramètres des frais
GAS_LIMIT = 200000
GAS_PRICE = 5  # En gwei

# Slippage (tolérance en pourcentage)
SLIPPAGE = 0.5  # Exemple : 0.5% de slippage

# Paramètres de surveillance
CHECK_INTERVAL = 10  # Intervalle en secondes pour vérifier les prix

# Contrôle des logs
LOG_LEVEL = "INFO"  # Peut être DEBUG, INFO, WARNING, ERROR