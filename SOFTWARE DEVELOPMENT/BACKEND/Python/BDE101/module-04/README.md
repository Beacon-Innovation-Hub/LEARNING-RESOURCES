# Module 04 — REST API Development

**Teaching release V1.5 · Intermediate · 30 planned hours**

Design, implement, test and document RESTful APIs. Eight lessons, 24 visual aids, six selectable explorers in the public classroom, 24 fictional industry scenarios, 32 ungraded knowledge checks and eight guided self-study activities.

[Public classroom](https://learn.beaconinnovationhub.co.za/learn/bde101/) · [Runnable inventory API practice project](practice-project/README.md) · [Canonical teaching data](module-04.json)

| Lesson | Topic | Minutes |
| --- | --- | --- |
| 04.01 | [API architecture and REST principles](04.01-api-architecture-rest-principles.md) | 180 |
| 04.02 | [HTTP methods, headers and status codes](04.02-api-http-methods-headers-status-codes.md) | 210 |
| 04.03 | [Introduction to Django REST Framework](04.03-introduction-django-rest-framework.md) | 210 |
| 04.04 | [Serializers and data validation](04.04-api-serializers-data-validation.md) | 240 |
| 04.05 | [API views, ViewSets and routers](04.05-api-views-viewsets-routers.md) | 240 |
| 04.06 | [CRUD API endpoints and error handling](04.06-api-crud-endpoints-error-handling.md) | 240 |
| 04.07 | [Filtering, searching, pagination and API versioning](04.07-api-filtering-search-pagination-versioning.md) | 240 |
| 04.08 | [OpenAPI documentation and API clients](04.08-api-openapi-documentation-clients.md) | 240 |

## Independent readiness project: Inventory management REST API

Build an independent inventory API with fictional data using an authorized local PostgreSQL database. The supplied isolated SQLite practice project is a guided starting point, not the independent submission. The project is self-study, not a graded assessment.

### Deliverables

- Design a product and supplier schema, relate them with a foreign key and apply migrations and database constraints.
- Implement explicit serializers, validation and CRUD endpoints under /api/v1/; protect writes and scope any private data.
- Implement searchable, filterable, ordered and bounded paginated product collections.
- Return appropriate status codes for invalid input, permission failures, missing resources and conflicts; do not expose internal exception details.
- Generate and validate an OpenAPI document and provide representative client requests and responses.
- Provide repeatable seed data, automated tests for positive and negative cases, a README and setup instructions without secrets.

### Self-review

- Verify the API uses fictional records and a disposable authorized local database rather than live BIH systems.
- Check CRUD behavior, validation, constraints, permissions, pagination and status codes using automated tests.
- Validate OpenAPI and compare it with real client responses.
- Explain a breaking contract change, transaction limitations and the next security improvements.

Formal member laboratories, grading and enrolment are not activated in this release.
