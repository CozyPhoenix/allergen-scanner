import json

# Load the current products
with open("products.json") as f:
    products = json.load(f)

updated = 0

for product in products:
    ingredients = product.get("ingredients", "").lower()

    if "gluten-free" in ingredients or "gluten free" in ingredients:
        if "wheat_gluten" in product.get("allergens", {}):
            del product["allergens"]["wheat_gluten"]
            updated += 1
            print(f"✅ Removed gluten allergen from: {product['name']}")

# Save changes back to file
with open("products.json", "w") as f:
    json.dump(products, f, indent=2)

print(f"\n🎉 Finished. {updated} products updated.")
