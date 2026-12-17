import os
import requests
import pandas as pd

os.makedirs("data/raw", exist_ok=True)

schemes = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

print("Fetching live NAV data from mfapi.in...\n")

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            json_data = response.json()
            nav_data = json_data.get("data", [])
            if nav_data:
                df = pd.DataFrame(nav_data)
                df["scheme_code"] = code
                df["scheme_name"] = json_data.get("meta", {}).get("scheme_name", name)
                output_path = f"data/raw/{name}_{code}.csv"
                df.to_csv(output_path, index=False)
                print(f"[SUCCESS] {name} ({code}): Saved {len(df)} rows -> {output_path}")
            else:
                print(f"[WARNING] {name} ({code}): No data found in response.")
        else:
            print(f"[ERROR] {name} ({code}): HTTP {response.status_code}")
    except Exception as e:
        print(f"[ERROR] {name} ({code}): {e}")

print("\nLive NAV fetch complete!")