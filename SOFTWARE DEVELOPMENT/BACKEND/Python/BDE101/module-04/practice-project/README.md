# BDE101 Module 04 — Fictional inventory REST API

This independent, loopback-only practice project accompanies lessons 04.01–04.08. It uses synthetic inventory records, Django 6.0, DRF 3.17 and drf-spectacular OpenAPI generation. Use Python 3.12–3.14. The local fixture uses SQLite; the independent competency project requires your own authorized local PostgreSQL database. Never deploy these demo settings, reuse real credentials or expose the development server.

From this directory, create a virtual environment and activate it according to your OS:

```bash
python -m venv .venv
python -m pip install -r requirements.txt
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py seed_demo
python manage.py test inventory
python manage.py spectacular --file schema.yaml --validate
python manage.py runserver 127.0.0.1:8000
```

Use a second local terminal. GET endpoints return only synthetic product records.

```bash
curl -i http://127.0.0.1:8000/api/v1/health/
curl -i 'http://127.0.0.1:8000/api/v1/products/?category=stationery&ordering=-quantity'
curl -H 'Accept: application/vnd.oai.openapi+json' http://127.0.0.1:8000/api/schema/
```

For the authorized write exercises, create a temporary local staff account with `python manage.py createsuperuser` and use its actual practice username with curl's `-u username` (enter its local password when prompted). Basic authentication here is for the loopback demo only; do not transmit credentials over an unencrypted network. Session authentication also supports CSRF-protected requests. Public read is an intentional synthetic catalogue policy, not suitable for private stock or customer information. Production authorization and token/session security are covered in Module 05.

```bash
curl -i -u YOUR_LOCAL_USERNAME -H 'Content-Type: application/json' \
  -d '{"sku":"P004","name":"Marker","category":"stationery","quantity":7,"price":"12.50"}' \
  http://127.0.0.1:8000/api/v1/products/
```

Use the returned numeric id for PUT, PATCH or DELETE. Only delete disposable sample records. API list responses are paginated (2 default, max 20). Query options: category, search, ordering, page and page_size. The v1 path is an explicit version prefix; a later incompatible version would get a distinct route and compatibility plan. The schema is generated from code; inspect it alongside tests because a schema alone cannot prove runtime authorization or business correctness. No actual stock reservation or concurrent stock adjustment is implemented.

Run the tests and schema validator before changing the API contract. The seed command is idempotent for the sample SKUs. Reset only a disposable practice database if you need a fresh starting dataset. Stop the local server with Ctrl+C. Do not commit the database, virtual environment, secrets or generated schema unless deliberately reviewed.
