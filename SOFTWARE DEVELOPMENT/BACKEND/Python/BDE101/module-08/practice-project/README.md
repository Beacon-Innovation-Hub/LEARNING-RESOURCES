# DeployLab — BDE101 Module 08

A production-like **local-only** Django REST API deployment, not a public service. It uses a fictional three-item inventory, Gunicorn, PostgreSQL, Docker Compose, separate migration and read-only runtime roles, and HTTP health checks. No actual cloud account, paid resources, learner records, private API, or production credentials are required.

## Requirements and start

Use Linux or WSL with Docker Engine and Docker Compose v2, Python 3.13 (3.12+ for the local tests), and Bash. Use only a dedicated disposable learning environment. Docker privileges can be powerful: do not run untrusted images or expose the Docker socket. Ensure local port 18080 is free.

```bash
python scripts/init_env.py
docker compose config --quiet
docker compose build web
docker compose up -d --no-build
python scripts/probe.py
docker compose ps -a
docker compose exec -T web python manage.py check_runtime_role
```

The initialization script generates private random values in .env and refuses to overwrite existing configuration. Do not print, commit, paste or publish .env, raw environment output, or backups. On Windows verify file access permissions separately; POSIX mode 0600 is not a Windows ACL. Do not regenerate passwords against an existing volume: PostgreSQL image initialization scripts only run for a new data directory.

### Routes (published only on loopback)

| Endpoint | Expected |
|---|---|
| `http://127.0.0.1:18080/health/live/` | 200, alive even if DB is temporarily unavailable |
| `http://127.0.0.1:18080/health/ready/` | 200 if database table readable; 503 otherwise |
| `http://127.0.0.1:18080/api/v1/items/` | 200, three fictional items (read-only) |

The web process runs Gunicorn as UID/GID 10001, with a read-only root filesystem and temporary /tmp; the web database role can read inventory but cannot write or create schema objects. The migration container uses the **privileged disposable owner** to initialize schema and demo rows, then exits. It is not a production owner-role design. The database has no published port. Container images and dependency ranges are a course baseline; a real release should use reviewed locked dependencies, image digests, vulnerability scanning and a separate credential management and migration-role strategy.

## Development checks without Docker

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export DEPLOYLAB_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
python -m ruff check .
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test inventory --noinput
```

The default database for these isolated tests is SQLite; TestCase uses a disposable test database. Gunicorn is a WSGI server; Django runserver is development-only. Use `python manage.py check --deploy` to review actual deployment warnings; local HTTP deliberately does not satisfy HTTPS/HSTS requirements. Production use requires HTTPS at a properly configured proxy, trusted host policy, a deliberate forwarded-header trust model, secure cookie settings where applicable, security review, encrypted secrets, backup retention and operational approval.

## Observe and recover

```bash
docker compose logs --tail 30 web
docker compose stop db
python scripts/probe.py --mode unready
docker compose start db
python scripts/probe.py
docker compose restart web
python scripts/probe.py
bash scripts/recovery_drill.sh
```

Stop only the lab DB, never an actual service. The probe demonstrates a real dependency outage and recovery: liveness remains 200, readiness and the list return 503 while the DB is stopped. Restarting web retains the named data volume. Gunicorn shows method/path/status/duration without the query string; paths can still be sensitive in real services, so review logging and redaction.

The recovery script takes a custom-format logical PostgreSQL dump to a private local file, computes its checksum, lists archive contents, creates a **new** restore database, restores with exit-on-error and compares exact ordered synthetic records. It will not overwrite the source. It retains the restore DB and backup for manual inspection; a backup on the same disk is not an off-site or disaster-recovery strategy. The measured exercise duration is not a production RTO; the snapshot is not point-in-time recovery. Never test restores in production or load untrusted dumps.

```bash
docker compose down
```

This removes lab containers and network but retains the named volume. Do not use `down -v` unless you explicitly intend to destroy this disposable lab database (including its restore copies) after retaining needed evidence. CI uses `down -v` only for its ephemeral job environment. A real cloud deployment is a separate authorized staging exercise and is not performed by these workflows.

## Release evidence

Keep the code revision, build and test output, readiness and outage recovery observations, runtime role check, backup archive checksum, restore comparison and actual measured drill duration. Document an environment separation plan, rollback decision, migration compatibility, RPO/RTO objectives, monitoring and remaining risks. Formal graded assessment and member labs are not activated here.
