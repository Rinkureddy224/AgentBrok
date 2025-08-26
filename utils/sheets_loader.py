import gspread
from google.oauth2.service_account import Credentials

# Define the scope
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# Path to your service account JSON
SERVICE_ACCOUNT_FILE = "YOUR_JSON_FILE"

# Authenticate and create the client
creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
client = gspread.authorize(creds)

# Open your spreadsheet
SHEET_NAME = "AgentBrok Portfolio"
sheet = client.open(SHEET_NAME).sheet1

# Final loader
def get_sheet_data():
    raw = sheet.get_all_records()

    portfolio = []
    for row in raw:
        try:
            portfolio.append({
                "stock": row["Stock"],
                "volume": int(row["Volume"]),
                "purchase_price": float(row["Purchase Price"])
            })
        except (KeyError, ValueError) as e:
            print(f"Skipping row due to error: {e}")
            continue

    return portfolio
