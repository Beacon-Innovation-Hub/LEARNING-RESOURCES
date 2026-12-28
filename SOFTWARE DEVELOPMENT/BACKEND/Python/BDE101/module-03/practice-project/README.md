# BDE101 Module 03 — Fictional learning catalogue

This small, independent Django 6.0 teaching project is the runnable companion for lessons 03.01–03.08. It is not the BIH application and must never be deployed as-is. It uses SQLite for isolated local practice; the final competency project asks learners to configure their own local PostgreSQL database with a dedicated authorized role and environment-based settings. Python 3.12–3.14 is required. No real learner data, production credentials or live endpoints are included.

From this directory, create a virtual environment, then use its interpreter to run:

```bash
python -m venv .venv
# Activate the environment for your operating system first.
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py seed_demo
python manage.py test catalog
python manage.py runserver 127.0.0.1:8000
```

Visit http://127.0.0.1:8000/health/ and http://127.0.0.1:8000/courses/. The sample has two published courses and one draft. The server is for local development only; stop it with Ctrl+C. For the staff form and admin, create a local superuser with `python manage.py createsuperuser` and sign in at /admin/. Never reuse production credentials. New form-created courses remain drafts. The example deliberately does not implement public registration or concurrent capacity enforcement; those are project extensions and later course topics.

Run `python manage.py makemigrations --check --dry-run` to verify the tracked migration matches models. Run `python manage.py test catalog` for the automated checks. Do not commit db.sqlite3, .venv or secrets. Use synthetic records only.
