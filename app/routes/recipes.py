import json

from flask import Blueprint, current_app, jsonify, request

from app.db import get_db
from app.difficulty import difficulty_score
from app.scoring import rank_recipes

bp = Blueprint("recipes", __name__)


@bp.route("/recipes", methods=["POST"])
def create_recipe():
    data = request.get_json(silent=True)
    if not data or "name" not in data or "ingredients" not in data:
        return jsonify({"error": "name and ingredients are required"}), 400

    name = data["name"]
    ingredients = data["ingredients"]
    steps = data.get("steps", [])

    db = get_db(current_app.config["DATABASE"])
    cursor = db.execute(
        "INSERT INTO recipes (name, ingredients, steps) VALUES (?, ?, ?)",
        (name, json.dumps(ingredients), json.dumps(steps)),
    )
    db.commit()
    new_id = cursor.lastrowid

    return jsonify(
        {
            "id": new_id,
            "name": name,
            "ingredients": ingredients,
            "steps": steps,
            "difficulty_score": difficulty_score(ingredients, steps),
        }
    ), 201


@bp.route("/recipes", methods=["GET"])
def list_recipes():
    db = get_db(current_app.config["DATABASE"])
    rows = db.execute("SELECT * FROM recipes").fetchall()

    recipes = [_row_to_recipe(row) for row in rows]
    return jsonify(recipes), 200


@bp.route("/recipes/<int:recipe_id>", methods=["GET"])
def get_recipe(recipe_id):
    db = get_db(current_app.config["DATABASE"])
    row = db.execute("SELECT * FROM recipes WHERE id = ?", (recipe_id,)).fetchone()

    if row is None:
        return jsonify({"error": "recipe not found"}), 404

    return jsonify(_row_to_recipe(row)), 200


@bp.route("/pantry/match", methods=["POST"])
def pantry_match_route():
    data = request.get_json(silent=True)
    if not data or "have" not in data:
        return jsonify({"error": "have (list of ingredients) is required"}), 400

    have = data["have"]

    db = get_db(current_app.config["DATABASE"])
    rows = db.execute("SELECT * FROM recipes").fetchall()

    recipes = [_row_to_recipe(row) for row in rows]
    ranked = rank_recipes(recipes, have)

    return jsonify(ranked), 200


def _row_to_recipe(row):
    ingredients = json.loads(row["ingredients"])
    steps = json.loads(row["steps"])
    return {
        "id": row["id"],
        "name": row["name"],
        "ingredients": ingredients,
        "steps": steps,
        "difficulty_score": difficulty_score(ingredients, steps),
    }
