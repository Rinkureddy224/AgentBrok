import yfinance as yf

def get_current_price(ticker):
    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="1d")
        if not data.empty:
            return round(data["Close"].iloc[-1], 2)
        else:
            print(f" No data found for symbol: {ticker}")
            return None
    except Exception as e:
        print(f"Error fetching price for {ticker}: {e}")
        return None

def enrich_stock_data(portfolio):
    enriched_data = []

    for row in portfolio:
        ticker = row.get("stock")
        purchase_price = row.get("purchase_price")

        current_price = get_current_price(ticker)

        if current_price is not None:
            gain_percent = ((current_price - purchase_price) / purchase_price) * 100
            row.update({
                "current_price": current_price,
                "gain_percent": round(gain_percent, 2)
            })
        else:
            row.update({
                "current_price": None,
                "gain_percent": None
            })

        enriched_data.append(row)

    return enriched_data
