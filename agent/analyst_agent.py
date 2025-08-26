import sys
import os
sys.path.append(os.getcwd())
from data.stock_analysis import analyze_stock

class AnalystAgent:
    def analyze(self, ticker):
        result = analyze_stock(ticker)
        


        signal = result.get("signal", "hold")
        reason = result.get("reason", "No reason provided")

        print(f"[ Analyst] {ticker}: {signal.upper()} – {reason}")
        return result
