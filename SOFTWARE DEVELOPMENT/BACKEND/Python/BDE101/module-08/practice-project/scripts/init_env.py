"""Create disposable local environment configuration without printing credentials."""
import os
import secrets
from pathlib import Path

path = Path(__file__).resolve().parent.parent / ".env"
values = {
    "DEPLOYLAB_SECRET_KEY": secrets.token_urlsafe(64),
    "DEPLOYLAB_OWNER_PASSWORD": secrets.token_urlsafe(32),
    "DEPLOYLAB_READER_PASSWORD": secrets.token_urlsafe(32),
    "DEPLOYLAB_PORT": "18080",
}
try:
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
except FileExistsError:
    raise SystemExit(".env already exists; keeping previous configuration") from None
with os.fdopen(descriptor, "w", encoding="utf-8") as output:
    for key, value in values.items():
        output.write(f"{key}={value}\n")
print("Created disposable local .env (keep private; never commit)")
