from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    words = ingredients.lower().replace(",", " ").split()
    for allowed in light_spell_allowed_ingredients():
        if allowed in words:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
