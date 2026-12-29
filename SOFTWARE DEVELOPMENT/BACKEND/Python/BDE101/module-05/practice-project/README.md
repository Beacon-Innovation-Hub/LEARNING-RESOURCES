# BDE101 Module 05 — Casebook, a fictional secure support API

**Learning fixture, localhost only.** It never connects to BIH, organizational systems, real accounts, real cases or production databases. The website serves reading material and precomputed visual models, not this runtime. Use Python 3.12–3.14, disposable SQLite and a local virtual environment. A production design needs a real identity provider, HTTPS, managed secrets, secure cookies, centralized logging, database isolation, gateway-level login protection, distributed limit enforcement and a revocation strategy.

## Set up

Create a virtual environment, activate it, then install the isolated dependencies. For Bash:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

For PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Set two different strong random keys in your current terminal environment. For Bash (do not print them, store them in shell history or commit them):

```bash
export BDE101_SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(48))')
export BDE101_JWT_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(48))')
```

For PowerShell:

```powershell
$env:BDE101_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(48))"
$env:BDE101_JWT_KEY = python -c "import secrets; print(secrets.token_urlsafe(48))"
```

The keys must remain unchanged during a practice session; replacing them invalidates corresponding existing sessions/tokens. Then:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py test cases
python manage.py provision_account member-a
python manage.py provision_account member-b
python manage.py provision_account reviewer
python manage.py runserver 127.0.0.1:8000
```

Each provisioning command prompts for a unique local-only password and validates it before hashing. Never reuse your real passwords. Run each account command only once for a fresh disposable database. The reviewer gets the fictional case-reviewers group, not staff or superuser privileges.

## Practice with the browser

Open http://127.0.0.1:8000/accounts/login/ and sign in with one practice account. Follow the portal link to view your authorized cases. Sign out using the form and repeat as a different user. The token form issues a five-minute local bearer credential through an authenticated, CSRF-protected POST; never save or share it. The test suite exercises session and bearer requests without copying tokens manually.

## Access contract

| Request | Anonymous | Member | Reviewer |
| --- | --- | --- | --- |
| GET /api/v1/cases/ | 401 | Own list | All fictional cases |
| GET detail | 401 | Own, others 404 | All fictional cases |
| POST collection | 401 | Create with server-set owner | Create with server-set owner |
| PUT/PATCH detail | 401 | Own, others 404 | Own, others 403 |
| DELETE detail | 401 | Not implemented (405 for authorized route) | Not implemented |
| POST /api/token/ | 403 | Session + CSRF only | Session + CSRF only |

The fixture enforces server-side queryset scoping and object rules. A reviewer can read other records but cannot change them; the current role is checked from the database, not a token role claim. Any client-supplied owner/id field is rejected. Invalid data returns 400. Browser session writes require CSRF; bearer tokens are supplied explicitly in Authorization, not automatically in cookies. No cross-origin policy is opened. The token issuer is deliberately limited to a local session exercise: do not treat it as OAuth, OpenID Connect, or a production authentication service. Logout ends the server-side browser session; a previously issued bearer credential can remain valid for up to five minutes. Disabled users are rejected immediately; production needs deliberate per-token revocation, rotation, MFA and recovery policies.

The per-account teaching quota is 20 requests/minute across the API and token endpoint. It uses DRF and an in-process cache; this is not an exact distributed counter, anti-abuse guarantee or login brute-force defense. The standard Django login view uses CSRF, but this fixture does not implement a login attempt limiter. The audit evidence records route name, method, status and synthetic actor ID, not tokens, credentials, case text or query data. It is console-only, not an immutable audit service.

## Independent readiness project

Adapt the architecture to a new synthetic domain, specify access rules before writing code, and demonstrate allowed and denied cases with automated tests. Document session and token expiry, transport security, role scoping, CSRF and CORS, secure secret loading, a production login-limiting and revocation plan, and privacy-aware audit evidence. Keep it local until a separate deployment-security review.
