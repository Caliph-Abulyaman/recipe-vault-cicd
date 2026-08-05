import os

from dotenv import load_dotenv
from flask import Flask

from app.db import close_db, init_db

load_dotenv()


def create_app(config=None):
    app = Flask(__name__)

    app.config.from_mapping(
        SECRET_KEY=os.environ["SECRET_KEY"],
        DATABASE=os.environ.get("DATABASE_PATH", "recipe_vault.db"),
    )

    if config:
        app.config.update(config)

    if app.config["DATABASE"] == ":memory:":
        # Keep one connection alive for the app's whole lifetime — an
        # in-memory DB vanishes as soon as its connection closes, so this
        # single long-lived connection IS the database.
        app.config["DB_CONN"] = init_db(app.config["DATABASE"])
    else:
        init_db(app.config["DATABASE"]).close()

    app.teardown_appcontext(close_db)

    from app.routes.recipes import bp

    app.register_blueprint(bp)

    return app
