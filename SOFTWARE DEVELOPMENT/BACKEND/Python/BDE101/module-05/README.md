# Module 05 — Authentication, Authorization and Backend Security

**Teaching release V1.6 · Intermediate · 24 planned hours**

Seven lessons, 21 visual aids, seven selectable explorers in the public classroom, 21 fictional industry scenarios, 28 ungraded self-checks and seven guided self-study activities.

[Public classroom](https://learn.beaconinnovationhub.co.za/learn/bde101/) · [Runnable local Casebook security practice project](practice-project/README.md) · [Canonical teaching data](module-05.json)

| Lesson | Topic | Minutes |
| --- | --- | --- |
| 05.01 | [Introduction to application security](05.01-introduction-application-security.md) | 180 |
| 05.02 | [User management and secure password storage](05.02-user-management-secure-password-storage.md) | 210 |
| 05.03 | [Session-based authentication](05.03-session-based-authentication.md) | 210 |
| 05.04 | [Token-based and JWT authentication](05.04-token-based-jwt-authentication.md) | 240 |
| 05.05 | [Authorization, permissions and role-based access control](05.05-authorization-permissions-rbac.md) | 210 |
| 05.06 | [Input validation, CSRF, CORS and common vulnerabilities](05.06-input-validation-csrf-cors-vulnerabilities.md) | 210 |
| 05.07 | [Secrets management, rate limiting and security auditing](05.07-secrets-rate-limiting-security-auditing.md) | 180 |

## Independent readiness project: Secure authentication and authorization system

Build an independent fictional secure case or service-ticket backend using an isolated local system and authorized local database. Casebook is the runnable SQLite teaching fixture, not a production system or the independent submission. This readiness project is ungraded self-study.

### Deliverables

- Prepare a threat model, trust boundaries and a least-privilege role/action matrix for synthetic accounts and records.
- Implement validated account provisioning using maintained password hashers and a CSRF-protected session login/logout flow.
- Implement or integrate approved short-lived token verification with strict claim checks, active user resolution and a documented revocation/expiry policy.
- Enforce queryset scope, object-level permissions, server-derived ownership and explicit writable-field validation.
- Test allowed and denied session and bearer requests, cross-owner isolation, invalid inputs, missing CSRF and role/deactivation changes.
- Implement bounded local quota behavior and safe audit metadata; keep keys out of source and document production deployment controls including HTTPS, login protection, secret rotation and distributed rate limits.

### Self-review

- Ensure no real credentials, user data, external targets or BIH production systems are used.
- Check the permission matrix against automated positive and negative evidence and verify rejected actions do not mutate records.
- Explain the distinction between authentication, authorization, CSRF, CORS, token expiry and actual token revocation.
- Document practice limitations and identify controls requiring a separate production security review.

Formal member laboratories, grading and enrolment are not activated. Practice against synthetic local data only, never live BIH systems. The companion project does not implement a production identity provider, distributed rate limiting, login throttling or per-token revocation.
