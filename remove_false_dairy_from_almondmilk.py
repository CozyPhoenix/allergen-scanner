import json

# Load your products
with open("products.json") as f:
    products = json.load(f)

updated = 0

for product in products:
    ingredients = product.get("ingredients", "").lower()

    if "almondmilk" in ingredients:
        if "dairy" in product.get("allergens", {}):
            del product["allergens"]["dairy"]
            updated += 1
            print(f"✅ Removed dairy allergen from: {product['name']}")

# Save it back
with open("products.json", "w") as f:
    json.dump(products, f, indent=2)

print(f"\n🎉 Done! {updated} products updated.")
