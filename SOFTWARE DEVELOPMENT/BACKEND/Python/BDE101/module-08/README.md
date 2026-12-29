# Module 08 — Backend Deployment and Operations

**Teaching release V1.9 · Intermediate · 6 lessons · 18 learning hours**

Operate a production-like backend using six three-hour lessons and DeployLab, a local Django REST Framework/Gunicorn/PostgreSQL Compose project with secure configuration, CI, health checks, dependency recovery and verified logical database restore.

**Competency:** Deploy and maintain a backend application in a production-like environment.

| Lesson | Topic | Hours |
|---|---|---|
| 08.01 | [Development, staging and production environments](08.01-deployment-environments.md) | 3 |
| 08.02 | [Linux servers and production application servers](08.02-linux-production-servers.md) | 3 |
| 08.03 | [Environment configuration and database management](08.03-environment-config-database-management.md) | 3 |
| 08.04 | [Containerization with Docker](08.04-docker-containerization.md) | 3 |
| 08.05 | [CI/CD pipelines and cloud deployment](08.05-cicd-cloud-deployment.md) | 3 |
| 08.06 | [Monitoring, backups, recovery and application maintenance](08.06-operations-backups-recovery.md) | 3 |

18 visual aids · 6 selectable visual explorers on BIH Learning · 18 fictional industry scenarios · 24 ungraded knowledge checks · 6 guided practicals and independent challenges.

## Runnable practice project

[DeployLab setup, commands and limitations](practice-project/README.md). A local-only DRF API served by non-root Gunicorn with isolated PostgreSQL, one-shot migration service, separate runtime read-only role, named volume, liveness/readiness, real dependency stop/start probes and non-destructive logical backup/restore exercise. Actual cloud provisioning is deliberately outside the fixture. The independent project is distinct from the fixture.

## Module readiness project — Deploy a containerized Django REST API

Independently deploy a containerized fictional Django REST API in a dedicated local production-like environment. DeployLab is the runnable practice fixture, not the independent submission or an authorized public cloud deployment. Ungraded self-study.

### Deliverables

- Create an environment register and deployment diagram covering configuration, secret boundaries, networks, runtime identity, storage and security gaps.
- Implement an isolated containerized Django REST API with Gunicorn, non-root runtime, PostgreSQL, documented role/migration plan and liveness/readiness routes.
- Build and run the stack locally; record revision, tests, endpoint evidence, startup gates and web-restart durability.
- Create least-privilege CI with dependency, lint, migration, tests, build, smoke and recovery gates; plan separately approved artifact promotion.
- Simulate an authorized dependency outage, recover; dump and restore to a distinct database and verify exact synthetic records.
- Write an operations runbook, RPO/RTO, monitoring, rollback and cloud architecture with explicit cost, access and data approval requirements.

### Review criteria

- [ ] Confirm synthetic data and dedicated lab scope; no public exposure, production credentials, real customer data or paid cloud provisioning.
- [ ] Inspect HTTP contract, runtime role, migration/readiness, persistence and actual CI evidence.
- [ ] Inspect archive integrity, distinct restore target and data comparison; source remains unchanged and local duration is not a production SLA.
- [ ] Review environment/promotion rationale, monitoring, schema compatibility and remaining TLS, lock/digest, off-site backup, real workload and production role gaps.

[Machine-readable teaching pack](module-08.json) · [Course curriculum](../README.md)
