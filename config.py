# config.py
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    APP_MODE = os.environ.get("APP_MODE", "default")
    SECRET_KEY = os.environ.get("SECRET_KEY", "changeme")
    JWT_SECRET = os.environ.get("JWT_SECRET", "changeme")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")


class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or "sqlite:///dev.db"


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


class ProductionConfig(Config):
    DEBUG = False
    TESTING = False