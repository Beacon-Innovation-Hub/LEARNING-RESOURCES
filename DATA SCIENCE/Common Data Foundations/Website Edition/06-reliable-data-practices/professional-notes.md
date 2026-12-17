

<!-- professional:df002 -->

## DF002 — Data governance

## 1. What is data governance?

Data governance is the collection of policies, responsibilities, standards and processes that determine how an organisation manages its data.

It ensures that data is reliable, secure, available to authorised users and used responsibly.

For example, at BIH, participants should be able to access their own assessment results, but they should not be able to change their grades or access another participant's confidential information.

## 2. Data governance roles

| Role | Responsibility |
|---|---|
| Data owner | Accountable for a particular collection of data |
| Data steward | Maintains data quality and standards |
| Data custodian | Maintains technical storage and protection |
| Data producer | Creates or collects data |
| Data consumer | Uses data for analysis or decision-making |

## 3. The data life cycle



**lifecycle — static default state**



![Data life cycle](diagrams/lifecycle-1.svg)


Governance applies throughout the entire life cycle of data.



| Stage | Example |
|---|---|
| Collection | A learner submits a registration form |
| Storage | Their information is saved in a database |
| Processing | Their assessment average is calculated |
| Use | A tutor reviews their academic progress |
| Archiving | Inactive records are retained according to policy |
| Disposal | Records are securely removed when no longer required |

## 4. Metadata and data dictionaries

Metadata is information that describes other data.

For example, a photograph may contain metadata describing its creation date, dimensions and file size.

A data dictionary documents the meaning and permitted structure of fields in a dataset.

| Field | Data type | Description | Validation |
|---|---|---|---|
| student_id | Integer | Unique identifier | Required and unique |
| mark | Float | Assessment percentage | 0–100 |
| department | String | Academic department | Approved categories |
| date_joined | Date | Registration date | Valid date |

Additional lessons will cover data catalogues, lineage, ownership, retention policies, audit trails and master data management.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF002-L01 | Develop a data dictionary |
| DF002-L02 | Design a data life cycle policy |
| DF002-L03 | Assign data governance responsibilities |

**Career applications:** Data Steward, Data Engineer, Data Governance Analyst and Database Administrator.

### Additional teaching and visual examples

## DF002 — Data governance

### Visual 03 — Data lineage

Data lineage describes where information originates, how it changes and where it is eventually used.



**lineage — static default state**



![Process flow](diagrams/lineage-2.svg)



### Visual 04 — Data classification



**classification — static default state**



**Public**
Published course notes

**Internal**
Department meeting records

**Confidential**
Individual assessment results

**Restricted**
Highly sensitive personal information



**Real-life applications:** academic institutions, banks, hospitals, government departments and scientific research organisations.

#### Governance as accountable decisions

Governance assigns ownership, stewardship and decision rights. A data owner approves intended use; a steward maintains definitions and quality; a custodian operates storage and controls. A catalogue describes what exists; lineage records how data moves and changes.

For a disputed attendance metric, identify the owner, definition, source, transformation and approval history. A dashboard is not a substitute for a governed metric definition.

<!-- professional:df003 -->

## DF003 — Data security, privacy and POPIA

## 1. Data security

Data security refers to protecting information against unauthorised access, modification, disclosure, destruction or loss.

Three fundamental principles of information security are confidentiality, integrity and availability.



**cia — static default state**



![CIA triad](diagrams/cia-3.svg)



| Principle | Real-life example |
|---|---|
| Confidentiality | Only authorised personnel access student records |
| Integrity | Unauthorised users cannot alter examination marks |
| Availability | Students can access learning resources when required |

## 2. Data protection techniques

| Technique | Purpose |
|---|---|
| Encryption | Protects data by making it unreadable without the appropriate key |
| Hashing | Produces a digest for purposes such as integrity verification |
| Data masking | Conceals sensitive portions of information |
| Anonymisation | Removes identification capability |
| Pseudonymisation | Replaces identifying information with alternative identifiers |
| Access control | Restricts information according to permissions |
| Backups | Supports recovery following data loss |

## 3. Interactive simulation — Role-based access control



**BIH Access Control Simulator — static default state**



Inputs: role: Student.

| Permission | Status |
| --- | --- |
| View own profile | Allowed |
| View assigned learner results | Denied |
| Grade assigned assessments | Denied |
| Manage user permissions | Denied |
| Export authorised records | Denied |



Principle of least privilege: users should receive only the permissions required for their responsibilities.



## 4. Protection of Personal Information Act (POPIA)

POPIA is South African legislation regulating the processing of personal information.

The course will introduce its eight conditions for lawful processing in plain English.

| Condition | Practical meaning |
|---|---|
| Accountability | Take responsibility for compliance |
| Processing limitation | Collect and process information lawfully and proportionately |
| Purpose specification | Establish a clear purpose for collection |
| Further processing limitation | Restrict incompatible secondary uses |
| Information quality | Maintain accurate information |
| Openness | Be transparent about processing |
| Security safeguards | Protect personal information |
| Data subject participation | Respect individuals' information rights |

Students will also learn about sensitive information, lawful grounds for processing, ethical data collection, GDPR awareness and incident reporting.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF003-L01 | Mask sensitive information using Python |
| DF003-L02 | Design role-based access permissions |
| DF003-L03 | Conduct a simulated POPIA compliance review |

All practical exercises will use synthetic or appropriately anonymised data.

### Additional teaching and visual examples

## DF003 — Data security and privacy

### Visual 05 — Encryption and decryption



**encryption — static default state**



![Encryption and decryption](diagrams/encryption-4.svg)


Conceptual encryption example; the displayed ciphertext is illustrative.



### Visual 06 — Interactive data masking



**Personal Information Viewer — static default state**



Inputs: mode: masked.

|  |  |
| --- | --- |
| Full name | T***** E****** |
| Student number | ******1234 |
| Email address | t*****@example.com |
| Telephone | *** *** 4567 |
| Assessment mark | 85% |



Masking limits unnecessary exposure. It does not necessarily anonymise a record.



### Real-life application

A hospital may need to study the relationship between patients' ages and recovery periods without exposing their names or telephone numbers.

This introduces learners to:

- Privacy-preserving analysis.
- Data minimisation.
- Re-identification risks.
- Ethical use of sensitive datasets.
- Balancing analytical usefulness with privacy.

#### Privacy by design and risk

Data minimization collects only fields required for a legitimate purpose. Pseudonymized data can still be personal information when re-identification is possible. Access control, encryption, retention and audit logging protect different parts of the lifecycle; none alone establishes compliance.

Use fictional records for teaching. For a real system, document purpose, authorization, retention and access reviews under the organization's approved POPIA processes; escalate uncertain decisions to the responsible information officer.
