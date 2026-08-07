def pantry_match(recipe_ingredients, have_ingredients):
    """
    Given a recipe's required ingredients and a list of ingredients the
    user has on hand, return the percentage of the recipe that can be made.

    Matching is case-insensitive and whitespace-trimmed.
    """
    if not recipe_ingredients:
        return 0.0

    required = {ingredient.strip().lower() for ingredient in recipe_ingredients}
    have = {ingredient.strip().lower() for ingredient in have_ingredients}

    matched = required & have
    return round(len(matched) / len(required) * 100, 1)


def rank_recipes(recipes, have_ingredients):
    """
    Given a list of recipe dicts (each with an 'ingredients' list) and a
    list of ingredients on hand, return the recipes sorted by match
    percentage, descending. Each recipe dict gets a 'match_percent' key added.
    """
    ranked = []
    for recipe in recipes:
        match_percent = pantry_match(recipe["ingredients"], have_ingredients)
        ranked.append({**recipe, "match_percent": match_percent})

    return sorted(ranked, key=lambda r: r["match_percent"], reverse=True)
