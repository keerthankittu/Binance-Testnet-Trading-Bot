# Binance Futures Testnet Trading Bot

A structured, clean Python application to place orders on the Binance Futures Testnet (USDT-M). Built as an assessment task for the Python Developer role.

## Features
- **Core:** Places `MARKET` and `LIMIT` orders on USDT-M Futures.
- **Bonus Feature 1:** Supports a third order type: `STOP_MARKET`.
- **Bonus Feature 2:** Enhanced CLI with visual framing, strict input validation, and clear error messaging.
- **Architecture:** Clean separation of concerns (CLI layer, validation, API client, order logic, logging).

## Project Structure
```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py        # Binance client wrapper
│   ├── orders.py        # Order placement logic
│   ├── validators.py    # Strict input validation
│   └── logging_config.py# File logging setup
├── .env                 # API Credentials (ignored in git)
├── cli.py               # CLI entry point
├── requirements.txt
└── README.md

## Setup Instructions
1. Clone & Virtual Environment

Bash
git clone <your-repo-url>
cd trading_bot
python -m venv venv

# On Mac/Linux:
source venv/bin/activate  
# On Windows: 
venv\Scripts\activate
2. Install Dependencies

Bash
pip install -r requirements.txt
3. Configure API Keys

Create a .env file in the root directory.

Add your Binance Futures Testnet credentials:

Ini, TOML
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
Usage Examples
1. Place a Market Order (BUY 0.01 BTC)

Bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
2. Place a Limit Order (SELL 0.05 ETH at $3500)

Bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --qty 0.05 --price 3500
3. Place a Stop Market Order (BUY 0.01 BTC when price hits $75000)

Bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --qty 0.01 --price 75000