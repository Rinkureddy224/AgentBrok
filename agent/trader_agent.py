from trading.alpaca_trader import submit_buy_order, submit_sell_order

class TraderAgent:
    def trade(self, stock, action, quantity=1):
        symbol = stock["stock"]
        if action.lower() == "buy":
            submit_buy_order(symbol, quantity)
        elif action.lower() == "sell":
            submit_sell_order(symbol, quantity)
        else:
            print(f"[ Trader] No trade action taken for {symbol} ({action})")
def decide_and_trade(stock):
    action = stock.get("signal", "hold")  # buy/sell/hold from Analyst
    trader = TraderAgent()
    trader.trade(stock, action)
    return action