# Module 03 — Backend Development with Django

**BDE101 · Teaching release V1.4 · Beginner–Intermediate · 8 lessons · 28 hours**

Build functional database-driven Django applications from HTTP routing and MVT to models, migrations, ORM, forms, administration, middleware and reusable components.

[Full curriculum](../README.md) · [Interactive lessons on BIH Learning](https://learn.beaconinnovationhub.co.za/learn/bde101/) · [Runnable Django practice project](practice-project/README.md)

| Lesson | Topic | Minutes |
|---|---|---|
| 03.01 | [Introduction to web frameworks and Django](03.01-web-frameworks-and-django.md) | 180 |
| 03.02 | [Django installation, projects, apps and settings](03.02-django-installation-projects-apps-settings.md) | 180 |
| 03.03 | [Model-View-Template architecture](03.03-django-model-view-template-architecture.md) | 210 |
| 03.04 | [URL routing, views and HTTP responses](03.04-django-url-routing-views-http-responses.md) | 210 |
| 03.05 | [Django models and database migrations](03.05-django-models-and-database-migrations.md) | 240 |
| 03.06 | [Django ORM and database queries](03.06-django-orm-and-database-queries.md) | 240 |
| 03.07 | [Forms, validation, templates and administration](03.07-django-forms-validation-templates-administration.md) | 240 |
| 03.08 | [Middleware, application organization and reusable components](03.08-django-middleware-application-organization.md) | 180 |

## Learning resources

8 worked examples, 24 visual aids (flow diagrams and data tables), 6 selectable visual explorers, 24 industry scenario walkthroughs, 32 explained self-checks, 8 guided activities and 8 independent challenges. The companion project includes a tracked migration, views, routing, forms, admin, templates, middleware, synthetic seed command and automated tests.

## Learning management backend

Build a local Django learning management backend using a dedicated PostgreSQL practice database and fictional student/course data. The supplied SQLite catalogue is a tested teaching starting point, not the completed project. Submission and formal grading are not active.

### Deliverables

- A Django project with documented apps, environment configuration, named URLs and reusable templates; no real credentials or learner data.
- PostgreSQL schema with Course, Student, Enrolment and at least one additional domain entity, tracked migrations and appropriate keys and constraints.
- Read-only public catalogue and detail pages with publication/visibility rules; staff-only management forms with explicit permitted fields and server-side validation.
- ORM reports covering filtered results, related data and registrations including zero counts.
- A reusable service or query component and a simple non-sensitive middleware behavior, with documented responsibilities.
- Automated tests for routes, 404 and method handling, invalid and duplicate data, model constraints, visibility, authorization boundary and CSRF; a README with reproducible setup and sample output.

### Self-review

- Can a peer reproduce the local environment without real passwords or copied virtual environments?
- Are model changes accompanied by reviewed migration history?
- Do public queries exclude drafts and form writes require an appropriate access boundary?
- Can the learner explain MVT, middleware ordering, form validation and ORM queries?
- Do tests demonstrate rejected invalid inputs, missing records, unauthorized writes and correct reporting?
- Are SQLite teaching examples distinguished from the learner's PostgreSQL implementation, and is production deployment explicitly out of scope?

The canonical [module-03.json](module-03.json) drives the site and these readable notes. Visual models and scenarios are deterministic and do not execute learner code. The local practice project uses SQLite; the independent project calls for PostgreSQL. Formal labs, graded assessments and enrolment are not active.
