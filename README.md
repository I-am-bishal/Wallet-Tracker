# 🔍 Sepolia Wallet Tracker

A lightweight Python script that connects to the **Ethereum Sepolia Testnet** and fetches real-time wallet telemetry — balance and transaction count — directly from the blockchain using [web3.py](https://web3py.readthedocs.io/).

---

## ✨ Features

- ✅ Connects to Sepolia Testnet via a public RPC node (no API key required)
- 📦 Fetches the latest block height to verify connectivity
- 💰 Retrieves wallet balance (in SepoliaETH)
- 📊 Retrieves total transactions sent from a wallet (nonce)
- 🔐 Validates and checksums EVM wallet addresses automatically

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/I-am-bishal/Wallet-Tracker.git
cd Wallet-Tracker
```

### 2. Install dependencies
```bash
pip install web3
```

### 3. Run the script
```bash
python sepolia_tracker.py
```

### Expected output
```
Successfully connected to Ethereum Sepolia Testnet!
Latest Block Height: 11238606

--- Wallet Telemetry: 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045 ---
Balance: 58.707999626960772407 SepoliaETH
Total Transactions Sent: 0
```

---

## ⚙️ Configuration

Open `sepolia_tracker.py` and edit the following variables:

| Variable | Description | Default |
|---|---|---|
| `SEPOLIA_RPC_URL` | Public RPC endpoint for Sepolia | `https://sepolia.gateway.tenderly.co` |
| `target_wallet` | Wallet address to query | Vitalik's public address |

To track a different wallet, update `target_wallet` in the `__main__` block:

```python
target_wallet = "0xYourWalletAddressHere"
```

---

## 🛠️ Requirements

- Python 3.11+
- [`web3`](https://pypi.org/project/web3/) >= 7.0

---

## 🌐 RPC Endpoint

This script uses [`https://sepolia.gateway.tenderly.co`](https://sepolia.gateway.tenderly.co) as the default public RPC.  
You can swap it for any Sepolia-compatible RPC, such as:

- [Infura](https://infura.io/) — `https://sepolia.infura.io/v3/<API_KEY>`
- [Alchemy](https://www.alchemy.com/) — `https://eth-sepolia.g.alchemy.com/v2/<API_KEY>`
- [Tenderly](https://tenderly.co/) — `https://sepolia.gateway.tenderly.co` *(no key needed)*

---

## 📄 License

MIT
