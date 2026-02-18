import argparse
from bot.orders import market_order, limit_order
from bot.validators import *

def main():

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:
        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_type(args.type)
        qty = validate_qty(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n===== ORDER SUMMARY =====")
        print(symbol, side, order_type, qty, price)

        if order_type == "MARKET":
            res = market_order(symbol, side, qty)
        else:
            res = limit_order(symbol, side, qty, price)

        print("\n===== RESPONSE =====")
        print("OrderId:", res.get("orderId"))
        print("Status:", res.get("status"))
        print("ExecutedQty:", res.get("executedQty"))
        print("AvgPrice:", res.get("avgPrice"))

        print("\nSUCCESS")

    except Exception as e:
        print("\nFAILED:", e)


if __name__ == "__main__":
    main()
