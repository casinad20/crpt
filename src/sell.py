# Fichier : src/sell.py

from web3_client import web3
from config.settings import PANCAKE_ROUTER_ADDRESS, WBNB_ADDRESS, WALLET_ADDRESS, GAS_LIMIT, GAS_PRICE, SLIPPAGE
from utils import log_transaction
import time

def sell_token_optimized(token_address, amount_to_sell):
    try:
        router = web3.eth.contract(address=PANCAKE_ROUTER_ADDRESS, abi=ROUTER_ABI)
        min_eth = 0  # À calculer si vous voulez gérer le slippage
        txn = router.functions.swapExactTokensForETH(
            web3.toWei(amount_to_sell, 'ether'),
            min_eth,
            [web3.toChecksumAddress(token_address), WBNB_ADDRESS],
            WALLET_ADDRESS,
            int(time.time()) + 300
        ).buildTransaction({
            'from': WALLET_ADDRESS,
            'gas': GAS_LIMIT,
            'gasPrice': web3.toWei(GAS_PRICE, 'gwei'),
            'nonce': web3.eth.getTransactionCount(WALLET_ADDRESS)
        })
        signed_txn = web3.eth.account.signTransaction(txn, private_key=PRIVATE_KEY)
        tx_hash = web3.eth.sendRawTransaction(signed_txn.rawTransaction)
        log_transaction(tx_hash.hex(), "SELL", token_address, amount_to_sell)
        return tx_hash.hex()
    except Exception as e:
        print(f"Erreur lors de la vente : {e}")
        return None
