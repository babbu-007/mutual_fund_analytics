import os
import glob
import pandas as pd

RAW_DIR = "data/raw"
os.makedirs(RAW_DIR, exist_ok=True)

csv_files = glob.glob(os.path.join(RAW_DIR, "*.csv"))

if not csv_files:
    print(f"No CSV files found in '{RAW_DIR}/'. Please add the 10 provided CSV files there.")
else:
    print(f"Found {len(csv_files)} CSV files in '{RAW_DIR}/'.\n")
    for file in sorted(csv_files):
        df = pd.read_csv(file)
        print("=" * 60)
        print(f"File: {os.path.basename(file)}")
        print(f"Shape: {df.shape}")
        print(f"Columns & Data Types:\n{df.dtypes}")
        print("\nFirst 3 rows:")
        print(df.head(3))
        print("\nMissing values count:")
        print(df.isnull().sum()[df.isnull().sum() > 0])
        print("=" * 60 + "\n")

fund_master_path = os.path.join(RAW_DIR, "fund_master.csv")
nav_history_path = os.path.join(RAW_DIR, "nav_history.csv")

if os.path.exists(fund_master_path):
    fm = pd.read_csv(fund_master_path)
    print("\n--- FUND MASTER EXPLORATION ---")
    for col in ["fund_house", "amc", "category", "sub_category", "risk_grade"]:
        if col in fm.columns:
            print(f"Unique {col} ({fm[col].nunique()}):", fm[col].unique()[:10])

    if os.path.exists(nav_history_path):
        nav = pd.read_csv(nav_history_path)
        code_col_fm = next((c for c in ["scheme_code", "amfi_code"] if c in fm.columns), None)
        code_col_nav = next((c for c in ["scheme_code", "amfi_code"] if c in nav.columns), None)

        if code_col_fm and code_col_nav:
            fm_codes = set(fm[code_col_fm].dropna().astype(str))
            nav_codes = set(nav[code_col_nav].dropna().astype(str))
            missing = fm_codes - nav_codes
            print("\n--- AMFI CODE VALIDATION SUMMARY ---")
            print(f"Total codes in fund_master: {len(fm_codes)}")
            print(f"Total codes in nav_history: {len(nav_codes)}")
            print(f"Missing in nav_history: {len(missing)}")
        else:
            print("\nCould not find scheme_code/amfi_code column for validation.")
else:
    print("\nNote: Add 'fund_master.csv' and 'nav_history.csv' to 'data/raw/' to run validation.")