def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import (
        light_spell_allowed_ingredients
    )
    allowed = light_spell_allowed_ingredients()
    ingredients_list = ingredients.split(",")
    ingredients_list = [i.strip() for i in ingredients_list]
    if any(i.lower() in allowed for i in ingredients_list):
        return f"({ingredients.capitalize()} - VALID)"
    else:
        return f"({ingredients.capitalize()} - INVALID)"
