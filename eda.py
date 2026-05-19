import pandas as pd
import sys

try:
    file_path = 'Final_Majestic_to_AIM_jan-2016tomarch-2018.xlsx'
    df = pd.read_excel(file_path)
    print("--- INFO ---")
    df.info()
    print("\n--- HEAD ---")
    print(df.head())
    print("\n--- DESCRIBE ---")
    print(df.describe(include='all'))
    print("\n--- NULL VALUES ---")
    print(df.isnull().sum())
except Exception as e:
    print(f"Error: {e}")
