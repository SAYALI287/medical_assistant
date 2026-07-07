import requests, json, os

DRUGS = ["ibuprofen", "acetaminophen", "amoxicillin", "metformin", "aspirin"]

os.makedirs("data/raw", exist_ok=True)
print("Starting fetch...")

for drug in DRUGS:
    url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{drug}&limit=1"
    print(f"Requesting: {url}")
    try:
        resp = requests.get(url, timeout=10)
        print(f"Status code for {drug}: {resp.status_code}")
        data = resp.json()
        if "results" in data:
            with open(f"data/raw/{drug}.json", "w") as f:
                json.dump(data["results"][0], f, indent=2)
            print(f"Saved {drug}")
        else:
            print(f"No results found for {drug}. Response: {data}")
    except Exception as e:
        print(f"ERROR fetching {drug}: {e}")

print("Done. Check the data/raw folder for the downloaded JSON files.")
