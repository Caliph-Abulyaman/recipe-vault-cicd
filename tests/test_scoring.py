import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.scoring import pantry_match, rank_recipes


def test_pantry_match_full_match():
    recipe_ingredients = ["egg", "flour", "milk"]
    have = ["egg", "flour", "milk"]
    assert pantry_match(recipe_ingredients, have) == 100.0


def test_pantry_match_partial_match():
    recipe_ingredients = ["egg", "flour", "milk", "sugar"]
    have = ["egg", "flour"]
    assert pantry_match(recipe_ingredients, have) == 50.0


def test_pantry_match_no_match():
    recipe_ingredients = ["egg", "flour"]
    have = ["chicken", "rice"]
    assert pantry_match(recipe_ingredients, have) == 0.0


def test_pantry_match_case_insensitive():
    recipe_ingredients = ["Egg", "FLOUR"]
    have = ["egg", "flour"]
    assert pantry_match(recipe_ingredients, have) == 100.0


def test_pantry_match_empty_recipe_ingredients():
    assert pantry_match([], ["egg", "flour"]) == 0.0


def test_pantry_match_ignores_extra_have_ingredients():
    recipe_ingredients = ["egg"]
    have = ["egg", "flour", "sugar", "milk"]
    assert pantry_match(recipe_ingredients, have) == 100.0


def test_rank_recipes_orders_by_match_percent():
    recipes = [
        {"id": 1, "name": "Omelette", "ingredients": ["egg", "milk"]},
        {"id": 2, "name": "Toast", "ingredients": ["bread"]},
    ]
    have = ["egg", "milk"]

    ranked = rank_recipes(recipes, have)

    assert ranked[0]["name"] == "Omelette"
    assert ranked[0]["match_percent"] == 100.0
    assert ranked[1]["name"] == "Toast"
    assert ranked[1]["match_percent"] == 0.0
