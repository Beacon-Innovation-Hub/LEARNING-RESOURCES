# Module 02 — Database Management and SQL

**BDE101 · Teaching release V1.3 · Beginner · 8 lessons · 26 hours**

Design, implement, query and manage PostgreSQL relational databases through industry-based scenarios, visual aids and a university registration project.

[Full curriculum](../README.md) · [Visual and interactive lessons on BIH Learning](https://learn.beaconinnovationhub.co.za/learn/bde101/)

| Lesson | Topic | Minutes |
|---|---|---|
| 02.01 | [Introduction to databases and database management systems](02.01-database-management-systems.md) | 120 |
| 02.02 | [Relational and non-relational databases](02.02-relational-and-nonrelational-databases.md) | 180 |
| 02.03 | [PostgreSQL installation and configuration](02.03-postgresql-installation-configuration.md) | 180 |
| 02.04 | [Database design and entity-relationship diagrams](02.04-database-design-entity-relationship-diagrams.md) | 180 |
| 02.05 | [SQL: creating, reading, updating and deleting data](02.05-sql-crud-operations.md) | 240 |
| 02.06 | [Primary keys, foreign keys, constraints and relationships](02.06-database-keys-constraints-relationships.md) | 180 |
| 02.07 | [SQL joins, aggregation and subqueries](02.07-sql-joins-aggregation-subqueries.md) | 240 |
| 02.08 | [Normalization, transactions and indexes](02.08-normalization-transactions-indexes.md) | 240 |

## Learning resources

8 worked examples (7 SQL and one platform-dependent local setup example), 24 visual aids (flow diagrams and data tables), 5 selectable visual explorers, 24 industry scenario walkthroughs, 32 explained self-checks, 8 guided activities and 8 independent challenges.

## University course registration database

Build a local PostgreSQL database for a fictional university. This optional, ungraded project demonstrates relational design, integrity, reporting and transaction reasoning. Use synthetic data only; no formal submission or grading is enabled.

### Deliverables

- ERD covering students, lecturers, departments, programmes, courses and enrolments, including cardinalities and optionality.
- Normalized schema and PostgreSQL creation script defining keys, relationships, required fields and domain constraints.
- Fictional seed records and CRUD queries that include safe targeting and verification.
- Reports using JOIN, aggregation, HAVING and subqueries, including courses with zero registrations.
- Positive and negative integrity tests: duplicate enrolment, missing parent, invalid numeric data and required fields.
- Transaction rollback demonstration, index choice with EXPLAIN reasoning, and README documenting local setup and execution without secrets.

### Self-review

- Can a learner explain why each entity and relationship exists?
- Does the database reject invalid references and duplicate enrolments without relying solely on a frontend?
- Do reports include the intended unmatched entities and avoid double counting?
- Does rollback prevent a partially applied operation?
- Are normalization and index choices explained against actual requirements?
- Can a peer reproduce the database using only the documented local setup and synthetic scripts?

The canonical [module-02.json](module-02.json) drives the site and these readable notes. SQL examples are for disposable local sessions; visual models and scenarios are deterministic and do not execute learner SQL. Formal labs, graded assessments and enrolment are not active.
