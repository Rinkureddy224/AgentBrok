import alpaca_trade_api as tradeapi

# Replace with your real API key and secret
ALPACA_API_KEY = "YOUR_ALPACA_API_KEY"
ALPACA_SECRET_KEY = "YOUR_SECRET_KEY"
BASE_URL = "https://paper-api.alpaca.markets"

# Initialize API connection
api = tradeapi.REST(ALPACA_API_KEY, ALPACA_SECRET_KEY, BASE_URL, api_version='v2')


#  Check current account status
def get_account_info():
    account = api.get_account()
    return {
        "status": account.status,
        "equity": account.equity,
        "cash": account.cash
    }


#  Get all current positions
def get_positions():
    positions = api.list_positions()
    return [
        {
            "symbol": p.symbol,
            "qty": p.qty,
            "market_value": p.market_value
        } for p in positions
    ]


#  Submit a buy order
def submit_buy_order(symbol, qty):
    try:
        order = api.submit_order(
            symbol=symbol,
            qty=qty,
            side='buy',
            type='market',
            time_in_force='gtc'
        )
        print(f" Buy order submitted for {qty} shares of {symbol}")
        return order
    except Exception as e:
        print(f" Failed to place buy order for {symbol}: {e}")
        return None


#  Submit a sell order
def submit_sell_order(symbol, qty):
    try:
        order = api.submit_order(
            symbol=symbol,
            qty=qty,
            side='sell',
            type='market',
            time_in_force='gtc'
        )
        print(f" Sell order submitted for {qty} shares of {symbol}")
        return order
    except Exception as e:
        print(f" Failed to place sell order for {symbol}: {e}")
        return None
