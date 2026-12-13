import gspread
import config
import pandas as pd

# Define Google Sheets permissions
scopes = ["https://www.googleapis.com/auth/spreadsheets"]

# Authenticate using OAuth
client = gspread.oauth(
    credentials_filename=config.oauth_credentials,
    scopes=scopes
)

print("Connected successfully!")

# Open Google Spreadsheet
spread_sheet = client.open_by_key(config.sheet_credential)

# Select worksheet
sheet = spread_sheet.worksheet("Data_Automation")

# Read data
data = sheet.get_all_records()

# Convert into DataFrame
df = pd.DataFrame(data)

print(df.head())