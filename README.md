# Binance Futures Testnet Trading Bot

## Objective
A simplified Python trading bot to place orders on Binance Futures Testnet (USDT-M).

## Setup

1. Create a Binance Futures Testnet account
2. Generate API key & secret
3. Set environment variables:

Linux / Mac:
export BINANCE_API_KEY=your_key
export BINANCE_API_SECRET=your_secret

Windows:
setx BINANCE_API_KEY your_key
setx BINANCE_API_SECRET your_secret

4. Install dependencies:
pip install -r requirements.txt

## Run Examples

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000

## Logs
All API requests, responses, and errors are logged in:
logs/trading_bot.log

## Assumptions
- Only USDT-M Futures
- Testnet environment only
