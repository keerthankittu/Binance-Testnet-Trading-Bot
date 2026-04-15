import argparse
import sys
from dotenv import load_dotenv
from bot.logging_config import logger
from bot.validators import validate_inputs
from bot.orders import place_order

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(
        description="🚀 Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument('--symbol', type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, required=True, choices=['BUY', 'SELL', 'buy', 'sell'], help="Order side: BUY or SELL")
    parser.add_argument('--type', type=str, required=True, choices=['MARKET', 'LIMIT', 'STOP_MARKET', 'market', 'limit', 'stop_market'], help="Order type")
    parser.add_argument('--qty', type=float, required=True, help="Order quantity in base asset")
    parser.add_argument('--price', type=float, help="Target price (Required for LIMIT and STOP_MARKET)")

    args = parser.parse_args()

    try:
        logger.info(f"--- Starting new CLI session: {args.side.upper()} {args.type.upper()} {args.symbol.upper()} ---")
        
        print("\n=====================================")
        print(" 🤖 Binance Testnet Trading Bot")
        print("=====================================\n")

        validate_inputs(args.symbol, args.side, args.type, args.qty, args.price)

        print(f"📡 Placing {args.type.upper()} {args.side.upper()} order for {args.qty} {args.symbol}...")
        response = place_order(args.symbol, args.side, args.type, args.qty, args.price)

        print("\n✅ ORDER SUCCESSFUL ✅")
        print("-------------------------------------")
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Symbol       : {response.get('symbol')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        if response.get('avgPrice') and float(response.get('avgPrice')) > 0:
            print(f"Avg Price    : {response.get('avgPrice')}")
        print("-------------------------------------\n")

    except ValueError as ve:
        print(f"\n❌ VALIDATION ERROR: {ve}\n")
        logger.warning(f"Validation Error: {ve}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ API/EXECUTION ERROR: Please check bot.log for details.")
        print(f"Message: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()