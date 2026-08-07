import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.difficulty import difficulty_score


def test_difficulty_score_simple_recipe():
    assert difficulty_score(["egg"], ["Cook it"]) == 1


def test_difficulty_score_moderate_recipe():
    ingredients = ["egg", "flour", "milk", "sugar"]
    steps = ["Mix", "Pour", "Cook"]
    assert difficulty_score(ingredients, steps) == 2


def test_difficulty_score_complex_recipe():
    ingredients = ["flour", "yeast", "water", "salt", "sugar", "butter"]
    steps = ["Mix", "Knead", "Rest", "Shape", "Proof", "Bake"]
    assert difficulty_score(ingredients, steps) == 3


def test_difficulty_score_empty_recipe():
    assert difficulty_score([], []) == 1
