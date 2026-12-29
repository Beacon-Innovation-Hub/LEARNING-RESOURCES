# CatalogueLab — BDE101 Module 07
This isolated Django 6 practice project optimizes a synthetic public catalogue without changing its API representation. It is not a production service and contains no real customer data. Python 3.12+ (CI uses 3.13).

## Local setup
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py seed_demo
python manage.py benchmark_catalogue
python manage.py enqueue_report practice-report
python manage.py process_report practice-report
python manage.py process_report practice-report
python manage.py test catalogue --noinput
```
On Windows activate with `.venv\Scripts\Activate.ps1`. The default database is SQLite; the default cache is process-local LocMemCache (not shared by processes).

For HTTP exploration run `python manage.py runserver 127.0.0.1:8000` and GET:
- `/api/v1/catalogue/baseline/?limit=5` — intentionally inefficient teaching baseline.
- `/api/v1/catalogue/?limit=5` — identical content, eager loading.
- `/api/v1/catalogue/cached/` — fixed five rows, public cache with hit indicator.

## Optional isolated PostgreSQL and Redis
Use only a dedicated local learning database and Redis instance, not shared or production infrastructure. Create PostgreSQL database and role both named `bde101_perf`; grant the disposable role permission to create its dedicated test database. Set environment variables `PERF_DB=postgresql`, `PERF_POSTGRES_PASSWORD` to your local password, `PERF_CACHE=redis`. The loopback PostgreSQL port defaults to 5432 (`PERF_POSTGRES_PORT`) and Redis defaults to 6379 (`PERF_REDIS_PORT`), logical DB 15. The CI matrix provisions disposable containers. Never place real secrets in the repository. Repeat migrations/demo/tests in the selected database.

## Evidence and boundaries
Five rows require 11 SQL queries on the baseline (one products query plus one category and one tag query per product); optimized result uses two SQL queries, including a prefetch of tags. The warm cache uses zero SQL queries, not zero network calls. The benchmark reports actual local samples; do not interpret five samples as a production SLA. Inspect the plan with `python manage.py shell -c "from catalogue.selectors import public_products; print(public_products(5).explain())"`. An index can cost write/storage resources and a small table may still use a scan.

The cache uses a versioned public key, 30-second TTL, exact-key invalidation after a successful rename transaction, and Redis error fallback. Direct ORM writes bypass this policy; concurrent cache refills may return stale data, so this is not strong consistency or a stampede solution. No global cache flush. No authentication-dependent cache keys or real customer data.

Report jobs are persisted and processed by a separate manual CLI invocation. PostgreSQL locks the row when processing; SQLite does not provide equivalent row-lock semantics. Idempotence is demonstrated for the database-only report, not exactly-once external effects. There is no automatic retry scheduler, distributed worker, broker, or production capacity claim. The Django Tasks API is a contract, not a built-in execution worker.

## Deliverables
Record identical JSON responses, query counts, cold/warm cache evidence, invalidation and rollback tests, a repeatable report, and actual local measurements. Explain the modular boundaries and propose a scaling plan justified by measured bottlenecks before changing architecture.
