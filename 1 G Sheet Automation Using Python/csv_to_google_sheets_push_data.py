import gspread
from google.oauth2.service_account import Credentials
from gspread_dataframe import set_with_dataframe
import config
import pandas  as pd

file_path = r"C:\Users\kiran\Downloads\archive (1)\quick_commerce_data_modified_cleaned.csv"

df = pd.read_csv(file_path)
# print(df.head(2))
# print(df.shape[0])
# print(df.shape[1])

print(df.info())


result = df.groupby(['Company', 'City']).agg(total_orders = ('Items_Count','sum'), total_value = ('Order_Value','sum')).reset_index()
print(result)

rows = result.shape[0] + 1
cols = result.shape[1]

print(rows, cols)

scopes = ["https://www.googleapis.com/auth/spreadsheets"]

credentials = Credentials.from_service_account_file(config.credential_api, scopes=scopes)

client = gspread.authorize(credentials)

print("Connected")

spread_sheet = client.open_by_key(config.sheet_credential_quick_com)

sheet = spread_sheet.add_worksheet(title='Ecom_Data', rows=rows, cols=cols) 

set_with_dataframe(sheet, result)


