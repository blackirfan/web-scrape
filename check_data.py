import pandas as pd
import os

file_path = r"d:\personal\scrape\banbeis_data.xlsx"
if os.path.exists(file_path):
    df = pd.read_excel(file_path)
    print("Columns:", df.columns.tolist())
    print("\nLast 10 rows:")
    print(df.tail(10).to_string())
else:
    print("File not found.")
