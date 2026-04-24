# allergen_checker.py

ALLERGENS = {
    "dairy": [
        "milk", "cream", "cheese", "butter", "yogurt", "ghee", "whey", "casein", "lactose", "curds", "kefir",
        "sour cream", "custard", "evaporated milk", "condensed milk", "ricotta", "mozzarella", "parmesan", "cottage cheese"
    ],
    "egg": [
        "egg", "albumin", "egg whites", "egg yolk", "meringue", "ovoglobulin", "ovomucoid", "ovotransferrin", "lysozyme"
    ],
    "soy": [
        "soy", "soybean", "soya", "soy lecithin", "soy flour", "edamame", "tofu", "tamari", "miso", "natto", "shoyu"
    ],
    "peanut": [
        "peanut", "groundnut", "arachis", "peanut oil"
    ],
    "tree_nut": [
        "almond", "brazil nut", "cashew", "chestnut", "filbert", "hazelnut", "macadamia", "pecan", "pistachio", "walnut", "nut butters"
    ],
    "wheat_gluten": [
        "wheat", "gluten", "flour", "bread", "couscous", "bulgur", "spelt", "durum", "semolina", "farina", "graham", "malt", "triticale"
    ],
    "fish": [
        "anchovy", "bass", "catfish", "cod", "flounder", "grouper", "haddock", "hake", "halibut", "herring", "mackerel", "mahi mahi",
        "perch", "pike", "pollock", "salmon", "sardine", "snapper", "sole", "tilapia", "trout", "tuna"
    ],
    "shellfish": [
        "crab", "crayfish", "lobster", "prawns", "shrimp", "scampi", "barnacle", "clam", "cockle", "cuttlefish", "limpet", "mussels", "oyster", "periwinkle", "scallop", "snail", "squid", "whelk"
    ],
    "sesame": [
        "sesame", "tahini", "benne", "til"
    ],
    "mustard": [
        "mustard", "mustard seed", "mustard flour"
    ],
    "sulfites": [
        "sulfite", "sulphite", "sulfur dioxide", "potassium metabisulfite", "sodium bisulfite", "sodium metabisulfite"
    ],
    "corn": [
        "corn", "cornmeal", "corn syrup", "cornstarch", "maize", "hominy", "popcorn", "polenta"
    ],
    "yeast": [
        "yeast", "baker's yeast", "brewer's yeast", "nutritional yeast"
    ],
    "legumes": [
        "lentil", "chickpea", "pea", "black bean", "kidney bean", "navy bean", "lima bean", "mung bean"
    ],
    "fruit": [
        "banana", "apple", "mango", "kiwi", "pineapple", "pear", "melon", "watermelon", "papaya", "grape", "citrus", "orange", "lime", "lemon"
    ]
}

def check_allergens(ingredient_string):
    ingredient_string = ingredient_string.lower()
    result = {}

    for allergen, keywords in ALLERGENS.items():
        found = [kw for kw in keywords if kw in ingredient_string]
        if found:
            result[allergen] = found

    return result

# Optional test
if __name__ == "__main__":
    test = "Milk, sugar, whey protein, casein, cocoa, almonds"
    print(check_allergens(test))
