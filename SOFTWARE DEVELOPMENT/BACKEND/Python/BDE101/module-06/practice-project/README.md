# BDE101 Module 06 — OrderLab backend quality assurance

Local fictional order API with reproducible unit, database, REST API and regression tests. The website publishes precomputed teaching explorers, not a remote execution environment. This exercise never uses production accounts, transactions, external payment services or BIH data. The independent competency project is ungraded.

## Contract

- Products P001 and P002 exist only in disposable test fixtures. Price is a server-controlled Decimal expressed in ZAR with at most two decimal places.
- Quantity is an integer from 1 to 50 inclusive. The discount is 10% for quantities 10 and above. Round once to cents using ROUND_HALF_UP. No payments, tax, delivery or inventory reservation are implemented.
- POST /api/v1/orders/ accepts only sku and quantity, assigns the authenticated owner, and creates the order and its creation event in one atomic transaction. The order retains a price snapshot.
- GET /api/v1/orders/ and GET /api/v1/orders/{id}/ return only the caller's own orders. Unauthorized callers receive 401; another owner's record is 404. No edit or delete endpoints.
- Invalid or unavailable product input returns 400. An unexpected exception returns generic JSON 500; the minimal local audit logger records the exception type without the exception message or credentials. Successful order evidence is emitted only after commit.
- Basic authentication exists solely to demonstrate genuine request authentication in disposable local tests. Do not use this exercise on public HTTP or deploy these settings. Module 05 teaches production security design limitations.

## Setup and reproduce

Use Python 3.12–3.14. Work in this practice-project directory.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python manage.py check
python manage.py makemigrations --check --dry-run
python -m unittest orders.tests.test_pricing -v
python manage.py test orders --noinput --verbosity 2
ruff check .
coverage run manage.py test orders --noinput
coverage report
```

On Windows PowerShell use ` .\.venv\Scripts\Activate.ps1 ` to activate instead of source. The test runner creates and destroys a separate test database; never use a production connection or manually create real customer data. SQLite is default. To inspect HTML coverage locally, run `coverage html` and open htmlcov/index.html. Generated reports and the local database are ignored by Git. The report's combined statement/branch measure must meet the configured 85% gate. A passing coverage threshold does not establish correctness, security or complete requirements coverage.

## PostgreSQL

CI exercises the same suite on disposable SQLite and PostgreSQL 17. For an optional local PostgreSQL exercise, use an isolated database instance on loopback, not a reused organizational instance: database and role named bde101_qa, role allowed to create the dedicated test_bde101_qa database, with a unique local-only password. Set QA_DB_ENGINE=postgresql and QA_POSTGRES_PASSWORD in your current environment using an approved secure entry method. QA_POSTGRES_PORT defaults to 5432. No production connection URL is read. Run the same test commands. Unset QA_DB_ENGINE to return to SQLite. The GitHub workflow uses a synthetic password for its short-lived container only, not an actual secret.

## Guided failure-repair exercise (disposable copy)

In a separate disposable copy, change the threshold in pricing.py from quantity >= 10 to quantity >= 11. Run the targeted regression test:
```bash
python -m unittest orders.tests.test_regression.RegressionTests.test_threshold_regression -v
```
Expected: assertion failure (250.00 actual vs 225.00 expected). Restore the original rule, rerun the targeted test, then run the whole suite and quality gate. Never commit the deliberately broken copy to main. This demonstrates a regression without corrupting a live service.

## Test layers

- Pure unittest tests exercise Decimal calculations and input boundaries without Django or a database; use subTest for cases.
- Django TestCase exercises constraints, atomic writes, snapshots, rollback, and captured on-commit callbacks.
- TransactionTestCase proves an actual local commit and its audit callback.
- DRF APITestCase uses the in-process client for response shape, status, data effects, malformed JSON, cross-owner isolation, genuine Basic authentication and session CSRF; force_authenticate is a shortcut for policy tests, not proof of credential validation.
- Regression tests capture a specific requirement; mock tests replace a dependency or force a controlled failure, not an actual remote service.

## Independent project

Choose a new fictional REST API. Document requirements and expected error behavior; prepare a traceability matrix; build unit, database and API tests; reproduce and repair one regression; use controlled logging; run static checks, coverage and an isolated GitHub Actions workflow. Include both positive and denied cases and explain limitations (no load/concurrency tests, no actual payments, no production security assurance in the supplied fixture).
