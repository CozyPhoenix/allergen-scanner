import json
import requests
import time

# Load products
with open("products.json") as f:
    products = json.load(f)

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

API_URL = "https://api.upcitemdb.com/prod/trial/search"
updated_products = []

def name_words(s):
    return set(word.lower() for word in s.replace("&", "and").split() if len(word) > 2)

for product in products:
    name = product.get("name", "")
    has_barcode = "barcode" in product and len(product["barcode"]) >= 6

    if has_barcode:
        updated_products.append(product)
        continue  # skip products that already have barcodes

    print(f"🔍 Searching barcode for: {name}")

    try:
        response = requests.get(API_URL, params={"s": name}, headers=headers)
        data = response.json()

        if data.get("items"):
            found = False
            for item in data["items"]:
                title = item.get("title", "").lower()
                match_score = len(name_words(name) & name_words(title))
                if match_score >= 2:
                    upc = item.get("upc")
                    if upc:
                        product["barcode"] = upc
                        print(f"✅ Matched: {upc} → {title}")
                        found = True
                        break
            if not found:
                print("⚠️ No match found")
        else:
            print("❌ No results returned")

    except Exception as e:
        print(f"❌ API error for {name}: {e}")

    updated_products.append(product)
    time.sleep(1.5)

# Save updated file
with open("products.json", "w") as f:
    json.dump(updated_products, f, indent=2)

print(f"\n✅ Barcode update complete. Total with barcodes: {sum('barcode' in p for p in updated_products)}")
