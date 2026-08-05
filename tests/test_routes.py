import json


def test_list_recipes_empty(client):
    response = client.get("/recipes")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_recipe(client):
    response = client.post(
        "/recipes",
        data=json.dumps(
            {"name": "Omelette", "ingredients": ["egg", "milk"], "steps": ["Beat eggs", "Cook"]}
        ),
        content_type="application/json",
    )

    assert response.status_code == 201
    body = response.get_json()
    assert body["name"] == "Omelette"
    assert body["ingredients"] == ["egg", "milk"]
    assert "id" in body


def test_create_recipe_missing_fields(client):
    response = client.post(
        "/recipes",
        data=json.dumps({"name": "Omelette"}),
        content_type="application/json",
    )

    assert response.status_code == 400


def test_get_recipe_by_id(client):
    create_response = client.post(
        "/recipes",
        data=json.dumps({"name": "Toast", "ingredients": ["bread"], "steps": ["Toast it"]}),
        content_type="application/json",
    )
    new_id = create_response.get_json()["id"]

    response = client.get(f"/recipes/{new_id}")

    assert response.status_code == 200
    assert response.get_json()["name"] == "Toast"


def test_get_recipe_not_found(client):
    response = client.get("/recipes/999")
    assert response.status_code == 404


def test_pantry_match_route(client):
    client.post(
        "/recipes",
        data=json.dumps({"name": "Omelette", "ingredients": ["egg", "milk"], "steps": []}),
        content_type="application/json",
    )
    client.post(
        "/recipes",
        data=json.dumps({"name": "Toast", "ingredients": ["bread"], "steps": []}),
        content_type="application/json",
    )

    response = client.post(
        "/pantry/match",
        data=json.dumps({"have": ["egg", "milk"]}),
        content_type="application/json",
    )

    assert response.status_code == 200
    ranked = response.get_json()
    assert ranked[0]["name"] == "Omelette"
    assert ranked[0]["match_percent"] == 100.0
