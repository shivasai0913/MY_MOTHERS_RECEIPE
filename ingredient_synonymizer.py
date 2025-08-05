
import difflib

INGREDIENT_SYNONYMS = {
    "coriander": ["dhaniya", "kothimeera", "malli"],
    "green chili": ["hari mirch", "pachhi mirapakaya"],
    "curd": ["dahi", "thayir", "perugu"],
    "jaggery": ["bellam", "gur", "vellam"]
}

def suggest_synonyms(user_ingredient):
    for key, synonyms in INGREDIENT_SYNONYMS.items():
        if user_ingredient.lower() in synonyms or user_ingredient.lower() == key:
            return [key] + synonyms
        else:
            similarity = difflib.get_close_matches(user_ingredient.lower(), synonyms + [key], n=1, cutoff=0.8)
            if similarity:
                return [key] + synonyms
    return ["No known synonyms found 😔"]
