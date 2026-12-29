import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = secrets.token_urlsafe(48)
DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
ROOT_URLCONF = "cataloguelab.urls"
INSTALLED_APPS = ["catalogue"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True
TIME_ZONE = "UTC"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
if os.getenv("PERF_DB", "sqlite") == "postgresql":
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "bde101_perf",
        "USER": "bde101_perf",
        "PASSWORD": os.environ["PERF_POSTGRES_PASSWORD"],
        "HOST": "127.0.0.1",
        "PORT": os.getenv("PERF_POSTGRES_PORT", "5432"),
        "TEST": {"NAME": "test_bde101_perf"},
    }}
CACHES = {"default": {
    "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    "LOCATION": "cataloguelab",
    "KEY_PREFIX": "bde101-cataloguelab",
}}
if os.getenv("PERF_CACHE", "locmem") == "redis":
    CACHES["default"].update({
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": f"redis://127.0.0.1:{os.getenv('PERF_REDIS_PORT', '6379')}/15",
    })
