import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# 1. Accounts Configuration (Min 1, Max 5)
# Fill pannatha accounts-a empty-ah vitunga, loop skip pannidum.
ACCOUNTS = [
    {"name": "Acc_Main", "api_key": "YOUR_KEY", "secret": "YOUR_SECRET", "active": True},
    {"name": "Acc_Secondary", "api_key": "", "secret": "", "active": False},
    {"name": "Acc_3", "api_key": "", "secret": "", "active": False},
    {"name": "Acc_4", "api_key": "", "secret": "", "active": False},
    {"name": "Acc_5", "api_key": "", "secret": "", "active": False},
]

# 2. Allowed Symbols List
ALLOWED_SYMBOLS = [
    "XAUUSD", "BTCUSD", "EURUSD", "GBPUSD", 
    "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF"
]

def execute_matrix_trade(symbol, side, logic_type):
    """
    Intha function ellam active accounts-layum order place pannum.
    """
    for acc in ACCOUNTS:
        if acc["active"] and acc["api_key"]:
            # Real-time-la inga unga broker library (ccxt or local broker) varum
            print(f"--- Matrix Order Triggered ---")
            print(f"Account: {acc['name']}")
            print(f"Symbol: {symbol} | Action: {side.upper()} | Strategy: {logic_type}")
            # broker_api.place_order(symbol, side, qty)
        else:
            continue

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data received"}), 400

        symbol = data.get('symbol', '').upper()
        side = data.get('side', '').lower()
        logic = data.get('logic', 'JKSMC_CRT')

        # 3. Symbol Validation Logic
        # List-la illatha symbol-a skip panna:
        if symbol not in ALLOWED_SYMBOLS:
            print(f"Rejected: {symbol} is not in Allowed List.")
            return jsonify({"status": "ignored", "reason": "symbol_not_allowed"}), 200

        # 4. Run Matrix Execution
        execute_matrix_trade(symbol, side, logic)
        
        return jsonify({"status": "success", "processed_symbol": symbol}), 200

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # 24/7 run panna VPS-la 'pm2' or 'nohup' use pannunga
    app.run(host='0.0.0.0', port=5000)