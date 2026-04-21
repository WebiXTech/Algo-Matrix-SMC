import MetaTrader5 as mt5
from flask import Flask, request, jsonify

app = Flask(__name__)

# 1. Accounts Configuration (MetaTrader 5 Credentials)
# Matrix setup: Min 1, Max 5 accounts logic
ACCOUNTS = [
    {
        "name": "MT5_Demo_1",
        "login": 106098784,
        "password": "SaRi@t1m",
        "server": "MetaQuotes-Demo",
        "active": True
    },
    # Account 2-5 (Ippo empty-ah iruku, active: False-nu vechruken)
    {"name": "Acc_2", "login": 0, "password": "", "server": "", "active": False},
    {"name": "Acc_3", "login": 0, "password": "", "server": "", "active": False},
    {"name": "Acc_4", "login": 0, "password": "", "server": "", "active": False},
    {"name": "Acc_5", "login": 0, "password": "", "server": "", "active": False},
]

# 2. Allowed Symbols (Majors + XAUUSD + BTCUSD)
ALLOWED_SYMBOLS = [
    "XAUUSD", "BTCUSD", "EURUSD", "GBPUSD", 
    "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF"
]

def mt5_order(account, symbol, side):
    """Actual MT5 Order Execution Logic"""
    # MT5-kulla login pannanum
    if not mt5.initialize(login=account['login'], password=account['password'], server=account['server']):
        print(f"Failed to initialize Account {account['name']}, error code: {mt5.last_error()}")
        return

    # Side check (Buy/Sell)
    order_type = mt5.ORDER_TYPE_BUY if side == "buy" else mt5.ORDER_TYPE_SELL
    price = mt5.symbol_info_tick(symbol).ask if side == "buy" else mt5.symbol_info_tick(symbol).bid
    
    request_dict = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": 0.01,  # Default lot size, unga logic padi mathikalam
        "type": order_type,
        "price": price,
        "magic": 123456,
        "comment": "JKSMC Matrix Trade",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request_dict)
    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"Order failed for {account['name']}, retcode: {result.retcode}")
    else:
        print(f"✅ Order SUCCESS for {account['name']} on {symbol}")
    
    # mt5.shutdown() # Multiple accounts handle pannumpothu shutdown last-ah pannalam

def execute_matrix_trade(symbol, side, logic_type):
    for acc in ACCOUNTS:
        if acc["active"] and acc["login"] != 0:
            print(f"--- Triggering Matrix: {acc['name']} ---")
            mt5_order(acc, symbol, side)

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.json
        if not data: return jsonify({"error": "No data"}), 400

        # TradingView-la irunthu vara ticker handling (e.g., OANDA:XAUUSD -> XAUUSD)
        raw_symbol = data.get('symbol', '').upper()
        symbol = raw_symbol.split(':')[-1] if ':' in raw_symbol else raw_symbol
        
        side = data.get('side', '').lower() # 'buy' or 'sell'
        logic = data.get('logic', 'JKSMC_TOOLKIT')

        if symbol not in ALLOWED_SYMBOLS:
            print(f"Skipping {symbol}: Not in Allowed List")
            return jsonify({"status": "ignored"}), 200

        execute_matrix_trade(symbol, side, logic)
        return jsonify({"status": "executed", "symbol": symbol}), 200

    except Exception as e:
        print(f"Webhook Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 Matrix Algo Server is Running...")
    app.run(host='0.0.0.0', port=5000)