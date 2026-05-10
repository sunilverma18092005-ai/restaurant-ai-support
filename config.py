"""Configuration values for NEBULA DINING AI."""

import os


BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Simple development configuration.

    SECRET_KEY should be replaced with an environment variable in production.
    """

    SECRET_KEY = os.environ.get("SECRET_KEY", "nebula-dev-secret-change-me")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///" + os.path.join(BASE_DIR, "instance", "database.db"),
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAIL_SUPPRESS_SEND = True
