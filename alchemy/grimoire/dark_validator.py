
from .dark_spellbook import (dark_spell_allowed_ingredients)


def validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    ingredients_list = ingredients.split(",")
    ingredients_list = [i.strip() for i in ingredients_list]
    if any(i.lower() in allowed for i in ingredients_list):
        return f"({ingredients.capitalize()} - VALID)"
    else:
        return f"({ingredients.capitalize()} - INVALID)"
