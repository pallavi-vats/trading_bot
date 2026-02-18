# Binance Futures Trading Bot

A modular Python CLI application that places **Market** and **Limit** orders on the Binance Futures Testnet (USDT-M).
Built as part of a technical assessment to demonstrate API integration, clean architecture, validation, logging, and error handling.

---

## Setup

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Create `.env` file

Add your Binance Testnet API credentials:

```
BINANCE_API_KEY=your_key
BINANCE_SECRET_KEY=your_secret
```

---

## Usage

### Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
```

---

## Output

The program prints:

* order summary
* order ID
* status
* executed quantity
* average price (if available)

---

## Logs

Logs are automatically saved to:

```
logs/bot.log
```

Logs include:

* API request parameters
* API responses
* error details

---

## Assumptions

* Only **USDT-M Futures** symbols supported
* Exchange enforces price and quantity precision
* Designed for **Testnet environment only**

---

## Project Structure

```
bot/
  client.py
  orders.py
  validators.py
  logging_config.py

cli.py
```

---

## Notes

Tested successfully with both **MARKET** and **LIMIT** orders on Binance Futures Testnet.
