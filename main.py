
import pandas as pd

FILE_PATH = "data/sales.xlsx"

# Open the Excel workbook
excel = pd.ExcelFile(FILE_PATH)

print("\n========== EXCEL WORKBOOK ==========")

# Display all sheet names
print("Sheet names:", excel.sheet_names)

# Inspect each sheet
for sheet_name in excel.sheet_names:

    print(f"\n========== SHEET: {sheet_name} ==========")

    df = pd.read_excel(FILE_PATH, sheet_name=sheet_name)

    # Dataset dimensions
    print("\nRows and columns:", df.shape)

    # Column names
    print("\nColumns:")
    print(df.columns.tolist())

    # Data types
    print("\nData types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # First two records
    print("\nFirst two records:")
    print(df.head(2).to_string(index=False))

print("\n========== INSPECTION COMPLETE ==========")
