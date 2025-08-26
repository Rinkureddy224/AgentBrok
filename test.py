from utils.sheets_loader import get_sheet_data

portfolio = get_sheet_data()
print("Portfolio loaded:")
for stock in portfolio:
    print(stock)
