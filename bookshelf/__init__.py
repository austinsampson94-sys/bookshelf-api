# bookshelf/__init__.py
from flask import Flask

from config import (
    Config,
    DevelopmentConfig,
    ProductionConfig,
    TestingConfig,
)
from .extensions import db, migrate

CONFIG_MAP = {
    "default": DevelopmentConfig,
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name="default"):
    app = Flask(__name__)
    config_class = CONFIG_MAP.get(config_name, Config)
    app.config.from_object(config_class)
    app.config["CONFIG_NAME"] = config_name

    print(f"APP_MODE={app.config['APP_MODE']}")

    db.init_app(app)
    migrate.init_app(app, db)

    from .main import bp as main_bp

    app.register_blueprint(main_bp)

    return app