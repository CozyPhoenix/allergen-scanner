from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from bs4 import BeautifulSoup
import time
import json
from allergen_checker import check_allergens

# Setup browser
options = Options()
# options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
actions = ActionChains(driver)

def dismiss_popup():
    try:
        popup = driver.find_element(By.XPATH, "//div[contains(text(), 'Pickup')]")
        popup.click()
        print("✔️ Dismissed pickup popup")
        time.sleep(2)
    except NoSuchElementException:
        pass

def scroll_intelligently_until_done():
    print("🔄 Smart scrolling...")

    last_seen = -1
    tries = 0

    while True:
        # Scroll down about 75% of screen height
        driver.execute_script("window.scrollBy(0, window.innerHeight * 0.75);")
        time.sleep(4)

        # Hover over the last product to trigger lazy load
        try:
            products = driver.find_elements(By.XPATH, "//a[contains(@href, '/products/')]")
            if products:
                actions.move_to_element(products[-1]).perform()
        except Exception as e:
            print("⚠️ Hover failed:", e)

        # Count product elements
        count = len(driver.find_elements(By.XPATH, "//a[contains(@href, '/products/')]"))
        print(f"📦 {count} products loaded...")

        if count == last_seen:
            tries += 1
        else:
            tries = 0
            last_seen = count

        if tries >= 2:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)
            print("✅ Finished scrolling.\n")
            break

def extract_product_links():
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    product_cards = soup.select("a[href*='/products/']")
    return ["https://shop.sprouts.com" + a['href'] for a in product_cards]

def scrape_product_details(url):
    print(f"➡️ Visiting: {url}")
    driver.get(url)
    time.sleep(5)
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
        try:
            with open(filename) as f:
                existing = json.load(f)
        except FileNotFoundError:
            existing = []

        names_seen = {p["name"] for p in existing}
        combined = existing + [p for p in new_data if p["name"] not in names_seen]

        with open(filename, "w") as f:
            json.dump(combined, f, indent=2)

        print(f"💾 Saved {len(combined)} total products to {filename}")
    except Exception as e:
        print("❌ Save error:", e)

if __name__ == "__main__":
    print("🚀 Starting full smart-scroll scrape...")

    category_urls = [
        "https://shop.sprouts.com/store/sprouts/collections/n-deli",
        "https://shop.sprouts.com/store/sprouts/collections/n-bakery",
        "https://shop.sprouts.com/store/sprouts/collections/n-bulk",
        "https://shop.sprouts.com/store/sprouts/collections/n-dairy",
        "https://shop.sprouts.com/store/sprouts/collections/n-meat-seafood",
        "https://shop.sprouts.com/store/sprouts/collections/n-grocery-aisles",
        "https://shop.sprouts.com/store/sprouts/collections/n-frozen",
        "https://shop.sprouts.com/store/sprouts/collections/n-vitamins-body-care",
        "https://shop.sprouts.com/store/sprouts/collections/n-beer-wine"
    ]

    try:
        with open("products.json") as f:
            existing_products = json.load(f)
            existing_names = {p["name"] for p in existing_products}
    except FileNotFoundError:
        existing_products = []
        existing_names = set()

    all_links = set()

    for url in category_urls:
        print(f"\n🧭 Loading category: {url}")
        driver.get(url)
        time.sleep(5)
        dismiss_popup()
        scroll_intelligently_until_done()
        links = extract_product_links()
        all_links.update(links)
        print(f"✅ {len(links)} links collected from this category")

    print(f"\n🔗 Total unique product links: {len(all_links)}\n")

    scraped = []
    for link in all_links:
        details = scrape_product_details(link)

        if details["name"] in existing_names:
            print(f"⏭️ Skipped: {details['name']} (already exists)")
            continue

        allergens = check_allergens(details["ingredients"])
        print(f"📝 {details['name']} | Allergens: {allergens}")
        scraped.append({
            "name": details["name"],
            "ingredients": details["ingredients"],
            "allergens": allergens
        })
        existing_names.add(details["name"])

    save_to_json(scraped)
    driver.quit()
