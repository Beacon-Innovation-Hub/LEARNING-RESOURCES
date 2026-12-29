# Module 06 — Testing and Software Quality Assurance

**Teaching release V1.7 · Intermediate · 20 planned hours**

Six lessons, 18 visual aids, six selectable explorers in the public classroom, 18 fictional industry scenarios, 24 ungraded self-checks and six guided self-study activities.

[Public classroom](https://learn.beaconinnovationhub.co.za/learn/bde101/) · [Runnable local OrderLab QA project](practice-project/README.md) · [Canonical teaching data](module-06.json)

| Lesson | Topic | Minutes |
| --- | --- | --- |
| 06.01 | [Software testing principles](06.01-software-testing-principles.md) | 180 |
| 06.02 | [Unit testing with Python](06.02-unit-testing-with-python.md) | 210 |
| 06.03 | [Django integration and database testing](06.03-django-integration-database-testing.md) | 210 |
| 06.04 | [Automated REST API testing](06.04-automated-rest-api-testing.md) | 210 |
| 06.05 | [Logging, debugging and error handling](06.05-logging-debugging-error-handling.md) | 180 |
| 06.06 | [Code quality, GitHub workflows and continuous integration](06.06-code-quality-github-workflows-ci.md) | 210 |

## Independent readiness project: Automated test suite for a REST API

Build an independent automated QA suite for a new fictional REST API using a locally authorized disposable environment. OrderLab is the runnable practice fixture and starting point, not the independent submission or production service. This readiness project is ungraded self-study.

### Deliverables

- Document the REST API requirements, response contracts, data effects and a traceability matrix linking expected outcomes to tests.
- Write pure unittest cases for business rules with positive, negative, boundary and regression assertions; use a mock only at a clearly defined dependency boundary.
- Implement Django database integration tests for integrity constraints, related records, atomicity and rollback; distinguish captured callbacks from actual commit evidence.
- Implement DRF APIClient tests for response status, shape, amounts, persisted state, user isolation and malformed inputs; separately test real credential handling or CSRF where applicable.
- Reproduce a defect in a disposable copy, capture fail-before/pass-after evidence, and test safe logging and generic error handling.
- Create a least-privilege CI workflow with dependency, lint, migration, automated test and coverage checks. Record the actual results, scope, gate and remaining limitations; use SQLite and authorized disposable PostgreSQL where appropriate.

### Self-review

- Confirm no real user, payment, production database or external service data was used.
- Check traceability from requirements to positive, negative, denied and boundary outcomes; inspect assertions rather than test counts alone.
- Verify error cases leave records consistent and diagnostic evidence is safe to share.
- Review actual workflow and coverage evidence, distinguishing exercised code from proven behavior and naming remaining concurrency, load, deployment and security checks.

Formal member laboratories, grading and enrolment are not activated. OrderLab uses disposable local data, has 33 test methods and a configured 85% combined statement/branch coverage gate. See actual CI results for observed coverage. It does not process payments, test production performance or provide a production deployment.
