import pandas as pd
import os

raw_folder = "data/raw"

print("=" * 50)
print("MUTUAL FUND DATA INGESTION")
print("=" * 50)

for file in os.listdir(raw_folder):
    if file.endswith(".csv"):
        path = os.path.join(raw_folder, file)

        print(f"\nProcessing: {file}")

        df = pd.read_csv(path)

        print("Shape:", df.shape)
        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\n" + "-" * 50)