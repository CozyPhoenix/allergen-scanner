# allergen_checker.py

ALLERGENS = {
    "dairy": [
        "milk", "cheese", "cream", "butter", "casein", "whey", "lactose", "curds",
        "yogurt", "kefir", "ghee", "ricotta", "parmesan", "mozzarella", "evaporated milk", "condensed milk"
    ],
    "egg": [
        "egg", "egg white", "egg yolk", "albumin", "globulin", "ovalbumin", "ovomucoid", "lysozyme", "meringue"
    ],
    "peanut": [
        "peanut", "groundnut", "arachis oil", "peanut oil"
    ],
    "tree_nut": [
        "almond", "brazil nut", "cashew", "hazelnut", "macadamia", "pecan", "pistachio", "walnut", "filbert", "nut butter"
    ],
    "soy": [
        "soy", "soya", "soybean", "soy lecithin", "tamari", "edamame", "miso", "tofu", "textured vegetable protein", "tvp"
    ],
    "wheat_gluten": [
        "wheat", "gluten", "semolina", "spelt", "durum", "farina", "graham", "einkorn", "triticale", "malt"
    ],
    "fish": [
        "cod", "bass", "salmon", "trout", "tuna", "anchovy", "mackerel", "pollock", "sardine", "snapper", "haddock", "halibut"
    ],
    "shellfish": [
        "shrimp", "lobster", "crab", "scallop", "clam", "mussel", "oyster", "prawn", "crawfish", "crayfish"
    ],
    "sesame": [
        "sesame", "tahini", "benne seed", "til"
    ],
    "mustard": [
        "mustard", "mustard seed", "mustard flour", "mustard oil"
    ],
    "sulfite": [
        "sulfite", "sulphite", "sulfur dioxide", "potassium metabisulfite", "sodium bisulfite", "sodium metabisulfite"
    ],
    "corn": [
        "corn", "cornmeal", "corn flour", "corn syrup", "cornstarch", "maize", "hominy", "popcorn"
    ],
    "yeast": [
        "yeast", "baker's yeast", "brewer's yeast", "nutritional yeast"
    ],
    "legume": [
        "lentil", "chickpea", "black bean", "kidney bean", "lima bean", "navy bean", "mung bean", "split pea"
    ],
    "fruit": [
        "banana", "apple", "mango", "kiwi", "pineapple", "pear", "grape", "citrus", "lemon", "lime", "orange"
    ],
    "food_dye": [
        "red 40", "yellow 5", "blue 1", "blue 2", "green 3", "caramel color", "annatto", "beta carotene"
    ],
    "preservative": [
        "benzoate", "sodium benzoate", "nitrate", "nitrite", "bht", "bha", "tbHQ", "sorbate", "potassium sorbate"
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
    test = "Organic milk, whey protein, soy lecithin, red 40, potassium sorbate, shrimp"
    print(check_allergens(test))
