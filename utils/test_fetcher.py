from sheets_loader import get_sheet_data
from stock_price_fetcher import enrich_stock_data

portfolio = get_sheet_data()
enriched = enrich_stock_data(portfolio)

print("\n Enriched Stock Portfolio:")
for row in enriched:
    print(row)