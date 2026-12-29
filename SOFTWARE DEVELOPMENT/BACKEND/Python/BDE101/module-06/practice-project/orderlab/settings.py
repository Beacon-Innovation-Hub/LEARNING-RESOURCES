"""Isolated fictional QA fixture. Never point these settings at a production database."""
import os
from pathlib import Path
from secrets import token_urlsafe

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
# Ephemeral process-local fallback is for this disposable exercise, not production.
SECRET_KEY = os.environ.get("QA_SECRET_KEY") or token_urlsafe(48)
DEBUG = False
ALLOWED_HOSTS = ["127.0.0.1", "localhost", "testserver"]
ROOT_URLCONF = "orderlab.urls"
INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "rest_framework",
    "orders",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
]
database_engine = os.environ.get("QA_DB_ENGINE", "sqlite")
if database_engine == "postgresql":
    if not os.environ.get("QA_POSTGRES_PASSWORD"):
        raise ImproperlyConfigured("Set the isolated local QA PostgreSQL password.")
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "bde101_qa",
        "HOST": "127.0.0.1",
        "PORT": os.environ.get("QA_POSTGRES_PORT", "5432"),
        "USER": "bde101_qa",
        "PASSWORD": os.environ["QA_POSTGRES_PASSWORD"],
        "TEST": {"NAME": "test_bde101_qa"},
    }}
elif database_engine == "sqlite":
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }}
else:
    raise ImproperlyConfigured("QA_DB_ENGINE must be sqlite or postgresql.")
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Africa/Johannesburg"
USE_TZ = True
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.BasicAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "EXCEPTION_HANDLER": "orders.errors.safe_exception_handler",
}
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"orderlab.audit": {"handlers": ["console"], "level": "INFO", "propagate": False}},
}
