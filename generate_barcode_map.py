import json
import requests
import time

# Load scraped product names
with open("products.json") as f:
    products = json.load(f)

barcode_index = {}
headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

API_URL = "https://api.upcitemdb.com/prod/trial/search"

def name_words(s):
    return set(word.lower() for word in s.replace("&", "and").split() if len(word) > 2)

for product in products:
    name = product["name"]
    print(f"🔍 Searching UPC for: {name}")

    try:
        response = requests.get(API_URL, params={"s": name}, headers=headers)
        data = response.json()

        if data.get("items"):
            found = False
            for item in data["items"]:
                title = item.get("title", "").lower()
                match_score = len(name_words(name) & name_words(title))

                if match_score >= 2:  # Must share at least 2 meaningful words
                    upc = item.get("upc")
                    if upc:
                        barcode_index[upc] = name
                        print(f"✅ Match: {upc} → {title}")
                        found = True
                        break

            if not found:
                print("⚠️ No good match found")
        else:
            print("❌ No results from API")

    except Exception as e:
        print(f"❌ API error for {name}: {e}")

    time.sleep(1.5)

# Save to barcode_index.json
with open("barcode_index.json", "w") as f:
    json.dump(barcode_index, f, indent=2)

print(f"\n💾 Saved {len(barcode_index)} entries to barcode_index.json.")
