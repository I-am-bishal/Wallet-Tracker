import os
from web3 import Web3

# 1. Connect to the Ethereum Sepolia Testnet via a public RPC node
SEPOLIA_RPC_URL = "https://sepolia.gateway.tenderly.co"
web3 = Web3(Web3.HTTPProvider(SEPOLIA_RPC_URL))

def check_network_connectivity():
    """Checks if the script successfully connects to the blockchain network."""
    if web3.is_connected():
        print("Successfully connected to Ethereum Sepolia Testnet!")
        # Fetch current block number
        latest_block = web3.eth.block_number
        print(f"Latest Block Height: {latest_block}")
        return True
    else:
        print("Connection failed. Check your RPC URL.")
        return False

def analyze_wallet_telemetry(wallet_address):
    """Fetches real-time balance and transaction count for a specific wallet."""
    # Ensure the address is formatted correctly for EVM
    checksum_address = web3.to_checksum_address(wallet_address)
    
    # Fetch balance in Wei (smallest unit of Ether)
    balance_wei = web3.eth.get_balance(checksum_address)
    
    # Convert Wei to Ether
    balance_eth = web3.from_wei(balance_wei, 'ether')
    
    # Fetch total transactions sent by this wallet (Nonce)
    transaction_count = web3.eth.get_transaction_count(checksum_address)
    
    print(f"\n--- Wallet Telemetry: {checksum_address} ---")
    print(f"Balance: {balance_eth} SepoliaETH")
    print(f"Total Transactions Sent: {transaction_count}")

if __name__ == "__main__":
    if check_network_connectivity():
        # Example target wallet (Vitalik Buterin's public address or your own)
        target_wallet = "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
        analyze_wallet_telemetry(target_wallet)