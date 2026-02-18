from .client import BinanceClient

client = BinanceClient()

def market_order(symbol: str, side: str, qty: float):
    return client.place_order({
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": qty
    })


def limit_order(symbol: str, side: str, qty: float, price: float):
    return client.place_order({
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": qty,
        "price": price,
        "timeInForce": "GTC"
    })
