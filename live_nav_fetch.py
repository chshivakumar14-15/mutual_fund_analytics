import requests
import pandas as pd

scheme_code = "125497"

url = f"https://api.mfapi.in/mf/{scheme_code}"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("Scheme Name:")
    print(data["meta"]["scheme_name"])

    nav_data = pd.DataFrame(data["data"])

    nav_data.to_csv("data/raw/live_nav.csv", index=False)

    print("Live NAV data saved successfully!")
else:
    print("Failed to fetch data")