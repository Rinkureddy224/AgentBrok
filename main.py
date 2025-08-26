from utils.sheets_loader import get_sheet_data
from agent.analyst_agent import AnalystAgent
from agent.trader_agent import decide_and_trade
from utils.stock_price_fetcher import enrich_stock_data  

def main():
    # Step 1: Load portfolio from Google Sheets
    portfolio = get_sheet_data()
    print("\n Loaded Portfolio:")
    for stock in portfolio:
        print(stock)

    # Step 2: Enrich with current prices
    enriched_portfolio = enrich_stock_data(portfolio)

    # Step 3: Create an analyst agent
    analyst = AnalystAgent()

    print("\n Starting Analysis...")
    for stock in enriched_portfolio:
        try:
            ticker = stock['stock']

            # Step 4: Analyze
            analysis = analyst.analyze(ticker)

            # Step 5: Add analysis result to stock dict
            stock.update(analysis)

            # Step 6: Decide and trade
            decision = decide_and_trade(stock)

            print(f"\n {ticker} => Decision: {decision}")
        except Exception as e:
            print(f" Error processing {ticker}: {e}")

if __name__ == "__main__":
    main()
