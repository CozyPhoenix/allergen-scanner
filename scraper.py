from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time
import json
from allergen_checker import check_allergens

# Setup Chrome
options = Options()
# options.add_argument("--headless")  # Optional: hide browser window
driver = webdriver.Chrome(options=options)

def accept_store_prompt():
    print("🟨 Waiting for pickup popup...")
    try:
        pickup_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Pickup')]"))
        )
        pickup_option.click()
        print("✔️ Pickup selected.")
    except Exception as e:
        print("❌ Failed to select Pickup option:", e)

def scrape_product_links(categories, max_pages=10):
    all_links = set()

    for category in categories:
        print(f"\n🌾 Scraping category: {category}")
        for page in range(1, max_pages + 1):
            url = f"https://shop.sprouts.com/search?search_term={category}&page={page}"
            print(f"📄 Page {page}: {url}")
            driver.get(url)
            time.sleep(4)

            try:
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/products/')]"))
                )
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                product_cards = soup.select("a[href*='/products/']")
                links = ["https://shop.sprouts.com" + a['href'] for a in product_cards]
                print(f"🔗 Found {len(links)} links")
                all_links.update(links)
            except Exception as e:
                print(f"⚠️ Error on {url}: {e}")

    print(f"\n🧺 Total unique product links: {len(all_links)}\n")
    return list(all_links)

def scrape_product_details(url):
    print(f"➡️ Visiting: {url}")
    driver.get(url)
    time.sleep(6)
    soup = BeautifulSoup(driver.page_source, 'html.parser')

    try:
        name = soup.select_one(".e-6vf2xs").text.strip()
    except:
        name = "Unknown"

    try:
        ingredients = "Unknown"
        headers = soup.find_all("h2")
        for h in headers:
            if "Ingredients" in h.text:
                next_block = h.find_next("p", class_="e-tluef2")
                if next_block:
                    ingredients = next_block.get_text().strip()
                    break
    except Exception as e:
        print("⚠️ Ingredient scrape error:", e)

    return {
        "name": name,
        "ingredients": ingredients
    }

def save_to_json(new_data, filename="products.json"):
    try:
        # Load existing data if file exists
        try:
            with open(filename) as f:
                existing = json.load(f)
        except FileNotFoundError:
            existing = []

        # Build a combined list with no duplicates (by name)
        names_seen = {p["name"] for p in existing}
        combined = existing + [p for p in new_data if p["name"] not in names_seen]

        # Save to file
        with open(filename, "w") as f:
            json.dump(combined, f, indent=2)

        print(f"💾 Saved {len(combined)} total products to {filename}")
    except Exception as e:
        print("❌ Save error:", e)

if __name__ == "__main__":
    print("🚀 Starting multi-category scrape...")
    accept_store_prompt()

    categories = ["snacks", "frozen", "dairy", "beverages", "bread"]  # No produce
    links = scrape_product_links(categories, max_pages=10)

    scraped = []

    for link in links:
        details = scrape_product_details(link)
        if details["ingredients"] == "Unknown":
            continue  # Skip useless entries
        allergens = check_allergens(details["ingredients"])
        print(f"📝 {details['name']} | Allergens: {allergens}")
        scraped.append({
            "name": details["name"],
            "ingredients": details["ingredients"],
            "allergens": allergens
        })

    save_to_json(scraped)
    driver.quit()
