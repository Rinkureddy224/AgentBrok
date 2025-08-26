from alpaca_trader import get_account_info, submit_buy_order, get_positions

print(" Account Info:", get_account_info())

# Example: Buy 1 share of AAPL
submit_buy_order("AAPL", 1)

print(" Current Positions:")
for pos in get_positions():
    print(pos)
