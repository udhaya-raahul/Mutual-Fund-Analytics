import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

print("Scheme:", data["meta"]["scheme_name"])

nav_df = pd.DataFrame(data["data"])

print(nav_df.head())
print("Total Records:", len(nav_df))

nav_df.to_csv("data/raw/nav_125497.csv", index=False)

print("CSV saved successfully!")

codes = [119551, 120503, 118632, 119092, 120841]

for code in codes:
    response = requests.get(
        f"https://api.mfapi.in/mf/{code}", timeout=30
    )
    response.raise_for_status()
    data = response.json()

    print(code, data["meta"]["scheme_name"])

    df = pd.DataFrame(data["data"])
    df.to_csv(f"data/raw/nav_{code}.csv", index=False)

    print("Records:", len(df))