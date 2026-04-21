# Binance Futures Trading Bot

A Python CLI trading bot for placing Market and Limit orders on Binance Futures Demo (USDT-M).

## Setup

### 1. Install dependencies
python -m pip install requests python-dotenv typer rich

### 2. Configure API credentials
Create a .env file in the root folder with:
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here

Get your keys from: https://demo.binance.com/en/my/settings/api-management

## How to Run

### MARKET order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 72000

## Logging
All logs saved to: logs/bot_YYYYMMDD.log

## Assumptions
- Uses Binance Futures Demo (demo-fapi.binance.com)
- LIMIT price must be within market range
- API keys must have Futures trading enabled