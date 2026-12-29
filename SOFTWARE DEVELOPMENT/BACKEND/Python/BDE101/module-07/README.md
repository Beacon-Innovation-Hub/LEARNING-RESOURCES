# Module 07 — Backend Architecture and Performance

**Teaching release V1.8 · Intermediate · 6 lessons · 18 learning hours**

Build maintainable backend architecture and optimize real data-access behavior using visual walkthroughs and CatalogueLab. Six three-hour lessons cover architecture, query optimization, caching, persistent jobs and performance evidence.

**Competency:** Improve application maintainability, responsiveness and resource efficiency.

| Lesson | Topic | Hours |
|---|---|---|
| 07.01 | [Monolithic, modular and microservice architectures](07.01-backend-architecture.md) | 3 |
| 07.02 | [Separation of concerns and software design principles](07.02-separation-of-concerns.md) | 3 |
| 07.03 | [Database query optimization](07.03-database-query-optimization.md) | 3 |
| 07.04 | [Caching and Redis](07.04-caching-and-redis.md) | 3 |
| 07.05 | [Background tasks and asynchronous processing](07.05-background-tasks-and-async.md) | 3 |
| 07.06 | [Performance monitoring and scalability fundamentals](07.06-performance-monitoring-and-scalability.md) | 3 |

18 visual aids · 6 selectable visual explorers on BIH Learning · 18 fictional industry scenarios · 24 ungraded knowledge checks · 6 guided practicals and challenges.

## Runnable practice project

[CatalogueLab setup, commands and limitations](practice-project/README.md). A synthetic Django catalogue compares 11 versus 2 SQL queries for five rows, illustrates cache-aside on LocMemCache and dedicated Redis, and models idempotent report processing. Actual timing is collected locally; it is not a production SLA. The independent project is distinct from the fixture.

## Module readiness project — Performance optimization of an existing API

Independently optimize a fictional local API while preserving its contract. CatalogueLab is a runnable teaching fixture, not the independent submission or production service. Ungraded self-study.

### Deliverables

- Write an architecture decision record and dependency diagram showing responsibilities, deployment boundaries and evidence for change.
- Establish a reproducible baseline using equivalent API responses and bounded local workload; identify N+1 queries and inspect query plans.
- Implement eager loading and justify any index with plan evidence; record actual query counts and local duration observations.
- Implement a scoped cache-aside policy with TTL, commit-aware invalidation, cache fallback and tests for cold/warm and rollback behavior.
- Persist and process a synthetic idempotent report job; demonstrate duplicate submission and rollback, distinguishing a manual invocation from a distributed worker.
- Produce a performance report, metrics-based scaling proposal, reproducible tests and documentation of remaining limitations.

### Review criteria

- [ ] Verify equivalent result shape, ordering and data with the same workload and meaningful tests.
- [ ] Inspect measured SQL and duration evidence with units, sample size and environment; do not equate SQL reduction with latency improvement.
- [ ] Check cache scope, invalidation, rollback, safe synthetic data, job idempotence and failure semantics.
- [ ] Review architecture and scaling rationale; explicitly identify untested concurrency, distributed delivery, actual capacity and production operations.

[Machine-readable teaching pack](module-07.json) · [Course curriculum](../README.md)
