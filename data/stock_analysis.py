import yfinance as yf

def analyze_stock(ticker, short_window=5, long_window=20):
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1mo")  # last 1 month data

    if hist.empty:
        return {"signal": "hold", "reason": "No historical data"}

    hist["SMA_short"] = hist["Close"].rolling(window=short_window).mean()
    hist["SMA_long"] = hist["Close"].rolling(window=long_window).mean()

    if hist["SMA_short"].iloc[-1] > hist["SMA_long"].iloc[-1]:
        return {"signal": "buy", "reason": "Bullish crossover (SMA)"}
    elif hist["SMA_short"].iloc[-1] < hist["SMA_long"].iloc[-1]:
        return {"signal": "sell", "reason": "Bearish crossover (SMA)"}
    else:
        return {"signal": "hold", "reason": "No crossover"}
