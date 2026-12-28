# Module 01 — Python Programming for Backend Development

**BDE101 · Teaching release V1.2 · Beginner · 10 lessons · 36 hours**

Develop Python programming competence through backend-oriented records, validation, reusable code, file processing and reproducible project structure.

[Full curriculum](../README.md) · [Interactive lessons on BIH Learning](https://learn.beaconinnovationhub.co.za/learn/bde101/)

| Lesson | Topic | Minutes |
|---|---|---:|
| 01.01 | [Python syntax, variables and data types](01.01-python-syntax-variables-data-types.md) | 180 |
| 01.02 | [Operators and expressions](01.02-operators-and-expressions.md) | 180 |
| 01.03 | [Conditional statements](01.03-conditional-statements.md) | 210 |
| 01.04 | [Loops and iterations](01.04-loops-and-iterations.md) | 210 |
| 01.05 | [Lists, tuples, dictionaries and sets](01.05-python-collections.md) | 240 |
| 01.06 | [Functions, parameters and scope](01.06-functions-parameters-and-scope.md) | 240 |
| 01.07 | [Object-oriented programming](01.07-object-oriented-programming.md) | 240 |
| 01.08 | [Exception handling and debugging](01.08-exception-handling-and-debugging.md) | 210 |
| 01.09 | [File handling and CSV, JSON and XML](01.09-file-handling-csv-json-xml.md) | 240 |
| 01.10 | [Modules, packages, virtual environments and dependencies](01.10-modules-packages-virtual-environments.md) | 210 |

## Python-based student management application

Build a command-line student management application using fictional data and Python's standard library. Apply lessons 01.01–01.10 before progressing to web frameworks. This is an optional ungraded competency project; no formal submission or grading is active.

### Deliverables

- A menu-driven program that supports creating, viewing, updating and deleting fictional student records using unique string IDs.
- Input validation for identifiers, marks and credits, with clear error messages and safe handling of invalid input.
- A Student class or equivalent coherent domain structure, with reusable validation and storage functions across separate modules.
- JSON persistence that reloads records between runs; CSV import/export of validated fictional records and a demonstration of parsing trusted sample XML.
- A README explaining setup, virtual environment, run commands, expected output and supported operations; no real personal data or credentials.
- Automated tests covering normal operations, duplicate IDs, missing records, invalid marks, empty input and save/reload behavior.

### Self-review

- Can a new user follow the README and run the project in a clean virtual environment?
- Does a duplicate ID preserve the existing student rather than silently overwriting it?
- Do invalid inputs produce useful feedback without claiming success?
- Does saved JSON reload correctly and do CSV/XML imports validate records before modifying state?
- Are the responsibilities split into understandable functions or classes, with tests covering boundaries?
- Can the learner explain the design decisions without relying on a framework or live assessment system?

The canonical [module-01.json](module-01.json) drives the site and is synchronized with these readable notes. Python examples execute locally; browser traces are precomputed. Formal labs, graded assessments and enrolment are not active.
