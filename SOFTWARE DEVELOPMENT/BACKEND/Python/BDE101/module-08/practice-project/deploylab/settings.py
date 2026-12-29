import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get("DEPLOYLAB_SECRET_KEY", "")
if len(SECRET_KEY) < 50:
    raise ImproperlyConfigured("Generate a disposable DEPLOYLAB_SECRET_KEY of at least 50 characters")
# HTTP on loopback is intentional for this local-only lab; not internet-ready.
DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
ROOT_URLCONF = "deploylab.urls"
WSGI_APPLICATION = "deploylab.wsgi.application"
INSTALLED_APPS = ["inventory", "rest_framework"]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    "UNAUTHENTICATED_USER": None,
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True
TIME_ZONE = "UTC"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
if os.getenv("DEPLOYLAB_DB_ENGINE", "sqlite") == "postgresql":
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "deploylab",
        "USER": os.environ["DEPLOYLAB_DB_USER"],
        "PASSWORD": os.environ["DEPLOYLAB_DB_PASSWORD"],
        "HOST": os.environ["DEPLOYLAB_DB_HOST"],
        "PORT": "5432",
        "OPTIONS": {"connect_timeout": 2},
        "CONN_MAX_AGE": 0,
    }}
elif os.getenv("DEPLOYLAB_DB_ENGINE", "sqlite") != "sqlite":
    raise ImproperlyConfigured("Use sqlite or postgresql for DEPLOYLAB_DB_ENGINE")

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"inventory": {"handlers": ["console"], "level": "INFO", "propagate": False}},
}
