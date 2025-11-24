# Fichier : src/buy.py

from web3_client import web3
from config.settings import PANCAKE_ROUTER_ADDRESS, WBNB_ADDRESS, WALLET_ADDRESS, GAS_LIMIT, GAS_PRICE, SLIPPAGE
from utils import log_transaction
import time

def buy_token_optimized(token_address, amount_in_bnb):
    try:
        router = web3.eth.contract(address=PANCAKE_ROUTER_ADDRESS, abi=ROUTER_ABI)
        min_tokens = 0  # À calculer si vous voulez gérer le slippage
        txn = router.functions.swapExactETHForTokens(
            min_tokens,
            [WBNB_ADDRESS, web3.toChecksumAddress(token_address)],
            WALLET_ADDRESS,
            int(time.time()) + 300
        ).buildTransaction({
            'from': WALLET_ADDRESS,
            'value': web3.toWei(amount_in_bnb, 'ether'),
            'gas': GAS_LIMIT,
            'gasPrice': web3.toWei(GAS_PRICE, 'gwei'),
            'nonce': web3.eth.getTransactionCount(WALLET_ADDRESS)
        })
        signed_txn = web3.eth.account.signTransaction(txn, private_key=PRIVATE_KEY)
        tx_hash = web3.eth.sendRawTransaction(signed_txn.rawTransaction)
        log_transaction(tx_hash.hex(), "BUY", token_address, amount_in_bnb)
        return tx_hash.hex()
    except Exception as e:
        print(f"Erreur lors de l'achat : {e}")
        return None
