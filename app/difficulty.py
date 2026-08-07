def difficulty_score(ingredients, steps):
    """
    Estimate a recipe's difficulty on a 1-5 scale based on ingredient
    count and step count.
    """
    ingredient_count = len(ingredients)
    step_count = len(steps)

    raw = (ingredient_count * 0.5) + (step_count * 1.0)

    if raw <= 3:
        return 1
    elif raw <= 6:
        return 2
    elif raw <= 10:
        return 3
    elif raw <= 15:
        return 4
    else:
        return 5
