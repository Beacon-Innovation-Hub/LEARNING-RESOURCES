

<!-- professional:df001 -->

## DF001 — Relational databases and SQL

## 1. Introduction to databases

A database is an organised collection of data that can be stored, accessed, updated and managed electronically.

Imagine a university with 20,000 students. It needs to store student names, registration details, academic results and course information.

Instead of keeping thousands of separate documents, the university can use a database.



**database examples — static default state**



![University](diagrams/database-examples-1.svg)

**University**
Student records



![Supermarket](diagrams/database-examples-2.svg)

**Supermarket**
Products and sales



![Hospital](diagrams/database-examples-3.svg)

**Hospital**
Patient records



### Types of databases

| Database type | Description | Examples |
|---|---|---|
| Relational | Stores data in related tables | PostgreSQL, MySQL, SQLite |
| Document | Stores document-like records | MongoDB |
| Key-value | Stores values associated with unique keys | Redis |
| Graph | Stores entities and their relationships | Neo4j |
| Column-oriented | Organises storage around columns for efficient analytical workloads | ClickHouse |

## 2. Relational database structure

A relational database organises information into tables consisting of rows and columns.



**relations — static default state**



TABLE: Students



| student_id | Name | Programme |
| --- | --- | --- |
| 101 | Thando | Data Science |
| 102 | Musa | Data Engineering |
| 103 | Ayanda | Data Analytics |



Primary key: student_id


![Process flow](diagrams/relations-4.svg)


TABLE: Results



| result_id | student_id | Mark |
| --- | --- | --- |
| 001 | 101 | 85 |
| 002 | 102 | 72 |
| 003 | 101 | 91 |



Foreign key: student_id



A **primary key** uniquely identifies a record in a table.

A **foreign key** references a key in another table, creating a relationship between the tables.

Other concepts to be introduced include database schemas, constraints, indexes, normalisation (1NF–3NF), cardinality and entity relationship diagrams.

## 3. Introduction to SQL

SQL stands for Structured Query Language. It is used to interact with relational databases.

| Command | Purpose |
|---|---|
| SELECT | Retrieve information |
| INSERT | Add information |
| UPDATE | Modify information |
| DELETE | Remove records |
| CREATE | Create database objects |
| WHERE | Filter records |
| GROUP BY | Group related records |
| ORDER BY | Sort results |
| JOIN | Combine related tables |

### Interactive simulation — SQL Query Explorer



**BIH SQL Studio — static default state**



Inputs: q: all; mark: 70.

```
SELECT * FROM students;
```




| ID | Student | Mark |
| --- | --- | --- |
| 101 | Thando | 85% |
| 102 | Musa | 72% |
| 103 | Ayanda | 91% |
| 104 | Lerato | 54% |
| 105 | Sibusiso | 42% |



5 rows returned



### 4. Connecting Python to databases

~~~python
import sqlite3
import pandas as pd

connection = sqlite3.connect("students.db")

df = pd.read_sql_query(
    "SELECT * FROM students",
    connection
)

print(df.head())

connection.close()
~~~

This connects the student's existing Python and Pandas knowledge to relational databases.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF001-L01 | Create a relational student database |
| DF001-L02 | Filter, aggregate and join tables using SQL |
| DF001-L03 | Connect Python and Pandas to SQLite |

**Career applications:** Data Analyst, Database Administrator, Data Engineer and Data Scientist.

### Additional teaching and visual examples

## DF001 — Relational databases and SQL

### Visual 01 — How databases work in a supermarket



**supermarket — static default state**



![Supermarket database](diagrams/supermarket-5.svg)


Each supermarket transaction may update several related database tables.



### Visual 02 — Understanding SQL JOIN operations



**joins — static default state**



![INNER JOIN](diagrams/joins-6.svg)

**INNER JOIN**



![LEFT JOIN](diagrams/joins-7.svg)

**LEFT JOIN**



![RIGHT JOIN](diagrams/joins-8.svg)

**RIGHT JOIN**



![FULL OUTER JOIN](diagrams/joins-9.svg)

**FULL OUTER JOIN**

Conceptual illustrations of matching and unmatched records. Actual SQL joins can produce multiple rows when keys have repeated matches.



### Real-life application — Inventory management

A supermarket sells 2,400 units of milk during a 30-day month.



$$
\text{Average daily demand}=\frac{2400}{30}=80
$$



If suppliers require three days to deliver new stock:



$$
\text{Expected demand during delivery}=80(3)=240
$$



With a safety stock of 40 units:



$$
\text{Reorder point}=240+40=280
$$



An SQL query could identify products whose remaining stock is below their estimated reorder point.

~~~sql
SELECT product_name, stock_quantity
FROM products
WHERE stock_quantity <= reorder_point;
~~~

This connects database operations to forecasting, supply chain management and business decisions.

#### Database design and analytical grain

A normalized operational database protects individual facts from inconsistent updates; an analytical warehouse often arranges facts and dimensions to answer reporting questions efficiently. Both need a declared grain, keys and integrity checks.

An order header and its line items have different grains. Summing an order total after joining to its items repeats the header value. Reconcile totals at the original grain before reporting.

## 07.01 — Introduction to databases

<!-- sql:sql-01 -->

A database is an organised collection of information. Imagine a supermarket with 10,000 customers. Paper receipts become difficult to search, update and reconcile. A database stores products, customers, suppliers, stock and transactions in a consistent way. A DBMS (database management system) is the software that manages stored information; SQL is the language used to instruct it. PostgreSQL is a DBMS; SQLite is an embedded database engine that needs no separate server.

| Type | Organisation | Example | Application |
|---|---|---|---|
| Relational | Related tables | PostgreSQL, SQLite, MySQL | Student registrations |
| Document | Flexible documents | MongoDB | Product catalogues |
| Key-value | Keys and values | Redis | Shopping carts |
| Graph | Nodes and relationships | Neo4j | Recommendations |
| Column-oriented | Columns for analytical workloads | ClickHouse | Millions of sales |

A supermarket uses its checkout, stock and supplier records to produce reports and decide when to reorder. The physical product is represented by a digital record. A purchase changes stock, not the product's identity. The database must keep the original transaction as evidence.

## Technical implementation
~~~sql
SELECT product_name, price FROM products;
UPDATE products SET stock = stock - 2 WHERE product_id = 101 AND stock >= 2;
~~~
The second command changes one product's stock. In production, the sale and stock deduction should be in a transaction, with a check that the update succeeded. Use only the fictional database in SQL Studio.

## Apply
Design tables for a supermarket, university and hospital. Identify five fields for each; do not store real patient information in practice.

#### Choose storage by access pattern

A relational database organizes data into related tables and supports queries and integrity constraints. Files can be useful for interchange, but concurrent updates and cross-table constraints need stronger coordination. A database engine is distinct from SQL, the language used to interact with it.

Identify whether the workload is transactional, analytical or a temporary exchange before choosing the storage system.

#### Supermarket database — static teaching guide

A central database connects independent operational records.

- Checkout → sales
- Warehouse → inventory
- Supplier → deliveries
- DBMS → reports
**Worked query**

```sql
SELECT product_name, stock FROM products ORDER BY product_id;
```




**sql s01 — static default state**



Inputs: Explore stage: Checkout → sales.

▶ Checkout → sales
↓
Warehouse → inventory
↓
Supplier → deliveries
↓
DBMS → reports

Selected stage **Checkout → sales**


```
SELECT product_name, stock FROM products ORDER BY product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Database type explorer — static teaching guide

Choose the type that fits the data and workload.

- Relational — Related tables and SQL — University registration
- Document — Flexible document fields — Catalogue
- Key-value — Unique keys and cached values — Shopping cart
- Graph — Nodes and edges — Social connections
- Column-oriented — Analytical column storage — Transaction analysis



**sql s02 — static default state**



Inputs: Choose: Relational.

Relational
↓
Related tables and SQL
↓
University registration


*Use the website SQL lesson for interactive controls and execution.*

#### Database, DBMS and SQL — static teaching guide

The database is the information, not the query language.

- Application requests information
- SQL expresses the instruction
- DBMS executes the instruction
- Database stores the records
**Worked query**

```sql
SELECT COUNT(*) AS products FROM products;
```




**sql s03 — static default state**



Inputs: Explore stage: Application requests information.

▶ Application requests information
↓
SQL expresses the instruction
↓
DBMS executes the instruction
↓
Database stores the records

Selected stage **Application requests information**


```
SELECT COUNT(*) AS products FROM products;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Inventory transaction — static teaching guide

Change quantity sold and the reorder threshold; compare the remaining stock.




**sql s04 — static default state**



Inputs: Opening stock: 20; Units sold: 6; Reorder point: 10.

Sold **6**

Remaining **14**

Remaining stock **14**

Unfulfilled demand **0**

Decision **Sufficient**

Stock resets to the selected opening quantity; sales cannot exceed available stock.


```
BEGIN;
UPDATE products SET stock=20 WHERE product_id=101;
UPDATE products SET stock=stock-6 WHERE product_id=101 AND stock>=6;
COMMIT;
SELECT stock AS remaining_stock FROM products WHERE product_id=101;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.02 — Relational database architecture

<!-- sql:sql-02 -->

A table is like a carefully structured spreadsheet. Each row is a record; each column describes an attribute. A schema defines table names, columns, data types, constraints and relationships. For example, a thermometer is represented as product ID 104, name Thermometer, price 250 and stock 8.

A primary key uniquely identifies a row. A foreign key references an existing key in another table. Two students may share a name but must have different IDs. A one-to-one relationship connects one employee to one profile; one-to-many connects a customer to orders; many-to-many connects students and courses through enrolments.

| Type | Meaning | Example |
|---|---|---|
| INTEGER | Whole number | Stock |
| DECIMAL | Exact fixed-point in supporting engines | Price |
| REAL | Approximate numeric value | Temperature |
| TEXT / VARCHAR | Text | Name |
| DATE | Calendar date in supporting engines | Sale date |
| BOOLEAN | Logical value | Active |
| BLOB | Binary data | Document |

SQLite uses flexible type affinity. DECIMAL does not guarantee exact arithmetic there; use integer cents for money in a real SQLite application.

~~~sql
CREATE TABLE student_records (
 student_id INTEGER PRIMARY KEY,
 student_name TEXT NOT NULL
);
CREATE TABLE results (
 result_id INTEGER PRIMARY KEY,
 student_id INTEGER NOT NULL REFERENCES student_records(student_id),
 subject TEXT NOT NULL,
 mark REAL NOT NULL CHECK(mark BETWEEN 0 AND 100)
);
~~~
Foreign keys are enabled in the BIH runtime. A foreign key prevents an academic result referring to a nonexistent student.

## Apply
Draw an ERD for students, courses and enrolments. Mark primary and foreign keys and the one-to-many relationships. Add fictional records and verify the join.

## Fact and dimension tables

A fact table stores measurable business events. A dimension table provides descriptive context. Imagine a receipt: quantity and the price charged are facts, while product, store, customer and date explain what happened.

| Fact table | Dimension tables |
|---|---|
| Sale ID, product key, store key, date key, quantity, unit price in cents | Product name/category, store city, calendar month |
| One row per order item (grain) | One row per dimension key |

Grain means exactly what one row represents. State the grain before designing the table. A fact table can also contain events with no numeric measure (a factless fact table). Revenue is an additive measure across disjoint sale items; unit price is not additive. Average price must be calculated with a suitable denominator. A dimension surrogate key is a warehouse-generated ID, distinct from a source business key.

~~~sql
SELECT p.product_name, SUM(f.quantity*f.unit_price_cents) AS revenue_cents
FROM dw_fact_sales f
JOIN dw_dim_product p ON p.product_key=f.product_key
GROUP BY p.product_key,p.product_name ORDER BY p.product_key;
~~~
Use the warehouse setup in SQL Studio. Each fact is linked to exactly one matching product, so joining to that dimension does not multiply revenue.

**Technical application:** Create a fact table at order-item grain, identify descriptive dimensions, calculate sales by product and compare the result with the raw fact total.

#### Relationships and referential integrity

A primary key identifies a row; a foreign key refers to an existing parent key. A nullable foreign key may represent an optional relationship. A many-to-many relationship uses a junction table with an appropriate uniqueness constraint.

An enrolment table links students to courses. A unique student-course pair prevents duplicate enrolments if that is the declared rule; it does not prevent a student from attending several courses.

#### Physical object to record — static teaching guide

A physical product becomes a row with named fields.

- Thermometer
- 104
- 250
- 8
**Worked query**

```sql
SELECT * FROM products WHERE product_id=104;
```




**sql s05 — static default state**



Inputs: Inspect physical object: Laptop.

Laptop
↓
Digital record



| ID | Product | Price (R) | Stock |
| --- | --- | --- | --- |
| 101 | Laptop | 12000 | 3 |




```
SELECT product_id,product_name,price,stock FROM products WHERE product_id=101;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Table structure and types — static teaching guide

Each row is one product; each column has a purpose.

- ID — Product — Price — Stock
- 101 — Laptop — 12000 — 3
- 102 — Mouse — 180 — 30
- 104 — Thermometer — 250 — 8
**Worked query**

```sql
PRAGMA table_info(products);
```




**sql s06 — static default state**



Inputs: Inspect column: ID.

| ID | Product | Price | Stock |
| --- | --- | --- | --- |
| 101 | Laptop | 12000 | 3 |
| 102 | Mouse | 180 | 30 |
| 104 | Thermometer | 250 | 8 |



Selected column **ID**



| ID |
| --- |
| 101 |
| 102 |
| 104 |




```
PRAGMA table_info(products);
```


*Use the website SQL lesson for interactive controls and execution.*

#### Primary and foreign keys — static teaching guide

Select a department ID to follow matching product records.




**sql s07 — static default state**



Inputs: Department: Computing.

Department primary key: 1
↓
Product foreign keys: 1



| Product ID | Product | Foreign key |
| --- | --- | --- |
| 101 | Laptop | 1 |




```
SELECT product_id,product_name,department_id FROM products WHERE department_id=1 ORDER BY product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### University ERD — static teaching guide

The junction table represents many-to-many membership.

- Students (PK student_id)
- Enrolments (FK student_id, FK course_id)
- Courses (PK course_id)



**sql s08 — static default state**



Inputs: Explore stage: Students (PK student_id).

▶ Students (PK student_id)
↓
Enrolments (FK student_id, FK course_id)
↓
Courses (PK course_id)

Selected stage **Students (PK student_id)**


*Use the website SQL lesson for interactive controls and execution.*

#### Fact versus dimension explorer — static teaching guide

Choose a sale event and follow its product and store keys.




**sql s54 — static default state**



Inputs: Sale line: Sale 1.

| Sale ID | Product key | Store key | Date key | Quantity | Price cents |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 20270115 | 2 | 18000 |



Product dimension → Mouse
↓
Store dimension → Durban

Revenue in cents **36000**


```
SELECT f.sale_id,p.product_name,s.city,f.quantity*f.unit_price_cents AS revenue_cents FROM dw_fact_sales f JOIN dw_dim_product p ON p.product_key=f.product_key JOIN dw_dim_store s ON s.store_key=f.store_key WHERE f.sale_id=1;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Fact measures and grain — static teaching guide

Distinguish event count, units and revenue.

- Number of line items — SELECT COUNT(*) AS line_items FROM dw_fact_sales;
- Total units — SELECT SUM(quantity) AS units FROM dw_fact_sales;
- Revenue by product — SELECT p.product_name,SUM(f.quantity*f.unit_price_cents) AS cents FROM dw_fact_sales f JOIN dw_dim_product p ON p.product_key=f.product_key GROUP BY p.product_key,p.product_name ORDER BY p.product_key;



**sql s55 — static default state**



Inputs: Query: Number of line items.

Experiment **Number of line items**

Predict the result, then run the query.


```
SELECT COUNT(*) AS line_items FROM dw_fact_sales;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.03 — Database design and normalisation

<!-- sql:sql-03 -->

Normalisation organises data to reduce unnecessary repetition. If a lecturer's contact information is repeated for hundreds of students, one changed phone number can leave inconsistent records. Store the lecturer once and reference the ID. An update anomaly is inconsistent repeated updates; an insertion anomaly prevents adding independent information; a deletion anomaly removes unrelated facts.

First normal form (1NF) removes repeating groups and puts one value in each cell. Second normal form (2NF) removes partial dependencies on a candidate key: course details depend on course ID, not the entire student-course composite key. Third normal form (3NF) removes inappropriate transitive dependencies: lecturer name depends on lecturer ID rather than course ID.

Start with student IDs and comma-separated courses. Expand into enrolment rows, separate course information, then separate lecturer information. A learner who deletes an enrolment must not accidentally delete the lecturer. Preserve the enrolments and student tables throughout.

~~~sql
CREATE TABLE lecturers(id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE courses(id INTEGER PRIMARY KEY, name TEXT, lecturer_id INTEGER REFERENCES lecturers(id));
CREATE TABLE students_normalised(student_id INTEGER PRIMARY KEY, student_name TEXT NOT NULL);
CREATE TABLE enrolments(student_id INTEGER NOT NULL REFERENCES students_normalised(student_id), course_id INTEGER NOT NULL REFERENCES courses(id),
 PRIMARY KEY(student_id,course_id));
~~~
The student foreign key now enforces the relationship to students_normalised. Both enrolment keys are required. Database normalisation is most useful in transactional systems. Some analytical systems deliberately denormalise for performance after considering trade-offs.

## Apply
Normalise a supermarket order table with repeated supplier phone numbers. Draw the ERD, then update one supplier record and verify consistency.

## Star and snowflake schemas

A star schema has a central fact table surrounded by descriptive dimension tables. Imagine a shop receipt at the centre, connected to product, store and date. In a star, product category is stored in the product dimension. A snowflake normalises dimensions into related tables: product links to category, and store can link to region. The fact grain stays unchanged.

| Star | Snowflake |
|---|---|
| Dimensions often denormalised | Dimensions split into related tables |
| Fewer joins for common reports | More joins to retrieve descriptive attributes |
| May repeat category descriptions | Reduces repeated descriptive values |
| Often simpler for BI users | Useful when hierarchy reuse or consistency matters |

Neither design is automatically faster; test the actual database and workload. Dimensional modelling is not the same as normalising an operational database.

~~~sql
-- Star
SELECT p.category,SUM(f.quantity*f.unit_price_cents) AS cents
FROM dw_fact_sales f JOIN dw_dim_product p ON p.product_key=f.product_key
GROUP BY p.category ORDER BY p.category;
-- Snowflake
SELECT c.category,SUM(f.quantity*f.unit_price_cents) AS cents
FROM dw_fact_sales f
JOIN dw_snow_product p ON p.product_key=f.product_key
JOIN dw_category c ON c.category_key=p.category_key
GROUP BY c.category ORDER BY c.category;
~~~
The two queries must return the same category totals for the supplied fixture. A different result suggests mismatched keys or unintended multiplication.

**Technical application:** Draw both ERDs, compare join paths, write equivalent category reports and verify their totals.

#### Functional dependencies and normalization

A functional dependency means one set of attributes determines another. First normal form removes repeating groups; second removes partial dependencies on a composite key; third removes inappropriate transitive dependencies. Normalization depends on the business rules, not just the number of columns.

If department code determines department name, storing both on every participant record risks inconsistent names after an update. Separate departments and reference their key.

#### Normalisation explorer — static teaching guide

Move repeating information into separate related tables.




**sql s09 — static default state**



Inputs: Normal form: Before.

| Student | Courses | Lecturers |
| --- | --- | --- |
| Ayanda | Python, SQL | Mokoena, Dlamini |
| Sam | Python | Mokoena |


*Use the website SQL lesson for interactive controls and execution.*

#### Duplication and update anomalies — static teaching guide

Compare repeated copies of a lecturer phone number against one shared record.




**sql s10 — static default state**



Inputs: Student records: 40.

Repeated **40**

Normalised **1**

Repeated values avoided **97.5%**


*Use the website SQL lesson for interactive controls and execution.*

#### Star versus snowflake schema — static teaching guide

Switch designs and inspect the relationships and query path.




**sql s56 — static default state**



Inputs: Warehouse model: Star.

![Star schema: fact linked to three dimensions](diagrams/sql-s56-10.svg)


Category join path **Fact → Product**


```
SELECT p.category,SUM(f.quantity*f.unit_price_cents) FROM dw_fact_sales f JOIN dw_dim_product p ON p.product_key=f.product_key GROUP BY p.category ORDER BY p.category;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Compare analytical results — static teaching guide

Both designs should yield identical category totals.

- Star — SELECT p.category,SUM(f.quantity*f.unit_price_cents) AS cents FROM dw_fact_sales f JOIN dw_dim_product p ON p.product_key=f.product_key GROUP BY p.category ORDER BY p.category;
- Snowflake — SELECT c.category,SUM(f.quantity*f.unit_price_cents) AS cents FROM dw_fact_sales f JOIN dw_snow_product p ON p.product_key=f.product_key JOIN dw_category c ON c.category_key=p.category_key GROUP BY c.category ORDER BY c.category;



**sql s57 — static default state**



Inputs: Query: Star.

Experiment **Star**

Predict the result, then run the query.


```
SELECT p.category,SUM(f.quantity*f.unit_price_cents) AS cents FROM dw_fact_sales f JOIN dw_dim_product p ON p.product_key=f.product_key GROUP BY p.category ORDER BY p.category;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.04 — Creating and modifying tables

<!-- sql:sql-04 -->

DDL changes structures (CREATE, ALTER, DROP); DML changes records (INSERT, UPDATE, DELETE); DQL retrieves data (SELECT); TCL manages transactions (COMMIT, ROLLBACK). DCL manages permissions (GRANT, REVOKE) in supporting databases.

~~~sql
CREATE TABLE equipment (
 id INTEGER PRIMARY KEY,
 name TEXT NOT NULL,
 stock INTEGER NOT NULL CHECK(typeof(stock) = 'integer' AND stock >= 0)
);
INSERT INTO equipment VALUES (1,'Calculator',15);
UPDATE equipment SET stock=12 WHERE id=1;
ALTER TABLE equipment ADD COLUMN category TEXT;
DELETE FROM equipment WHERE id=1;
~~~
CREATE builds a table; INSERT adds a row; UPDATE changes matching records; DELETE removes matching rows. Always preview the WHERE condition with SELECT before modifying rows. DROP TABLE removes the structure and records. Constraints include PRIMARY KEY, UNIQUE, NOT NULL, CHECK and FOREIGN KEY. A CHECK on its own may allow NULL, so use NOT NULL when required.

In SQLite, INTEGER affinity is not a guarantee of whole numbers: CHECK(typeof(stock) = 'integer') rejects fractional stock. Other engines enforce integer types differently.

Transactions group operations. The standard practice setup supplies warehouses 1 and 2 with stock 20 and 10. If stock is transferred from warehouse A to B, both changes must succeed together.
~~~sql
BEGIN;
UPDATE warehouses SET stock=stock-5 WHERE id=1;
UPDATE warehouses SET stock=stock+5 WHERE id=2;
COMMIT;
~~~
After the transfer on a fresh setup, stock is 15 in each warehouse; total stock remains 30. A real application must verify available stock and that each update affected the expected row, otherwise roll back. Run only on synthetic data.

## Apply
Create five records, test duplicate IDs, negative stock and missing required values; document errors. Practise ROLLBACK and confirm the original records remain.

#### Constraints, schema changes and transactions

NOT NULL, UNIQUE, CHECK and FOREIGN KEY constraints prevent different integrity failures. A schema change must consider existing data, defaults and compatibility. Transactions group related changes so a failure can roll back the whole logical operation.

Before changing a nullable column into a required field, inspect existing NULL values and define a migration plan; do not invent replacements without evidence.

#### SQL command categories — static teaching guide

Choose a command category.

- DDL — CREATE ALTER DROP — Structure
- DML — INSERT UPDATE DELETE — Records
- DQL — SELECT — Retrieval
- TCL — BEGIN COMMIT ROLLBACK — Transactions
- DCL — GRANT REVOKE — Permissions in supporting systems



**sql s11 — static default state**



Inputs: Choose: DDL.

DDL
↓
CREATE ALTER DROP
↓
Structure


*Use the website SQL lesson for interactive controls and execution.*

#### Create and modify table — static teaching guide

Run CREATE first; inspect the resulting schema.

- Create a table — CREATE TABLE IF NOT EXISTS demo_equipment(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
- Inspect columns — PRAGMA table_info(demo_equipment);



**sql s12 — static default state**



Inputs: Query: Create a table.

Experiment **Create a table**

Predict the result, then run the query.


```
CREATE TABLE IF NOT EXISTS demo_equipment(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
```


*Use the website SQL lesson for interactive controls and execution.*

#### CRUD operations — static teaching guide

These commands modify only the isolated practice database. Reset before repeating.

- Insert — INSERT INTO products VALUES(106,'Calculator',250,15,3);
- Update — UPDATE products SET stock=25 WHERE product_id=102;
- Delete — DELETE FROM products WHERE product_id=103;
- View — SELECT * FROM products ORDER BY product_id;



**sql s13 — static default state**



Inputs: Query: Insert.

Experiment **Insert**

Predict the result, then run the query.


```
INSERT INTO products VALUES(106,'Calculator',250,15,3);
```


*Use the website SQL lesson for interactive controls and execution.*

#### Transaction and rollback — static teaching guide

Run in sequence; COMMIT and ROLLBACK are alternatives.

- Start transaction — BEGIN;
- Change stock — UPDATE products SET stock=stock-1 WHERE product_id=101;
- Inspect — SELECT stock FROM products WHERE product_id=101;
- Undo — ROLLBACK;
- Commit instead — COMMIT;



**sql s14 — static default state**



Inputs: Query: Start transaction.

Experiment **Start transaction**

Predict the result, then run the query.


```
BEGIN;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Constraint validation — static teaching guide

Experiment with product ID, name, price and stock.




**sql s15 — static default state**



Inputs: Product ID: 106; Name: Calculator; Price: 250; Stock: 15.

Validation **Exercise rules satisfied**


```
INSERT INTO products VALUES(106, 'Calculator',250,15,3);
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.05 — Retrieving and filtering data

<!-- sql:sql-05 -->

SELECT chooses columns; FROM identifies a table; WHERE filters rows. ORDER BY arranges results. Think of choosing product names and prices from a shelf of products costing at most R500.

~~~sql
SELECT product_name, price FROM products
WHERE price <= 500 ORDER BY price ASC;
~~~
Expected: Notebook 60, Mouse 180, Thermometer 250, Keyboard 450. The laptop does not qualify. BETWEEN includes endpoints. IN matches a listed value. LIKE 'M%' matches a name beginning with M (case rules vary). IS NULL identifies a missing value; = NULL is not correct. LIMIT restricts returned rows after sorting; without ORDER BY there is no guaranteed result order.

~~~sql
SELECT product_name, stock FROM products WHERE stock <= 8 ORDER BY stock, product_id;
~~~
Returns Notebook 0, Laptop 3, Thermometer 8.

## Apply
Retrieve prices between 100 and 500; retrieve departments 1 or 2; find names beginning with M; find unassigned products; return three cheapest products. Predict each result before running it. Scientists can retrieve readings within a specified temperature range.

#### SQL three-valued predicates

SQL predicates may evaluate to true, false or unknown. A WHERE clause keeps only true rows, so comparison with NULL does not select missing values; use IS NULL or IS NOT NULL.

A price filter price > 100 excludes rows with missing prices. Report missing prices separately instead of interpreting exclusion as a price of zero.

#### SQL Query Explorer — static teaching guide

Adjust maximum price, in-stock condition and sorting.




**sql s16 — static default state**



Inputs: Maximum price (R): 500; Availability: All products; Sort: Lowest first.

| Product | Price | Stock |
| --- | --- | --- |
| Notebook | 60 | 0 |
| Mouse | 180 | 30 |
| Thermometer | 250 | 8 |
| Keyboard | 450 | 12 |



Matching rows **4**


```
SELECT product_name,price,stock FROM products WHERE price <= 500 ORDER BY price ASC,product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### NULL filtering — static teaching guide

Compare SQL's actual output for NULL.

- Missing department — SELECT product_name FROM products WHERE department_id IS NULL;
- Known department — SELECT product_name FROM products WHERE department_id IS NOT NULL;
- Incorrect comparison — SELECT product_name FROM products WHERE department_id = NULL;



**sql s17 — static default state**



Inputs: Query: Missing department.

Experiment **Missing department**

Predict the result, then run the query.


```
SELECT product_name FROM products WHERE department_id IS NULL;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Rows versus columns — static teaching guide

Choose which rows and columns to retain.




**sql s18 — static default state**



Inputs: Select: Columns.

| Product | Price |
| --- | --- |
| Laptop | 12000 |
| Mouse | 180 |
| Keyboard | 450 |
| Thermometer | 250 |
| Notebook | 60 |




```
SELECT product_name,price FROM products;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.06 — Sorting and logical operators

<!-- sql:sql-06 -->

AND requires both conditions; OR requires at least one; NOT reverses a condition. SQL evaluates AND before OR unless parentheses change grouping. NULL can produce UNKNOWN; WHERE retains only TRUE.

To find products costing at most R500 that are either out of stock or belong to Science:
~~~sql
SELECT product_name FROM products
WHERE price <= 500 AND (stock=0 OR department_id=3);
~~~
Without parentheses, an expensive Science product might incorrectly qualify. ORDER BY stock DESC, price ASC sorts by stock first, then price. DISTINCT removes repeated result values; it is not a replacement for careful duplicate identification.

| Expression | Result |
|---|---|
| 5=5 | TRUE |
| 5=3 | FALSE |
| 5=NULL | UNKNOWN |
| NULL=NULL | UNKNOWN |
| NULL IS NULL | TRUE |

## Apply
Write a stock prioritisation query for fictional hospital supplies, sorting by stock then expiry date. Compare AND and OR, and explain how missing category values affect NOT.

#### Deterministic ordering and logical precedence

AND normally binds more tightly than OR, but parentheses make the intended expression clear. Without ORDER BY SQL does not guarantee row order. Add a stable tie-breaker when using LIMIT or pagination.

ORDER BY score DESC, student_id ASC makes a top-ten selection reproducible when scores tie. Decide whether the task requires exactly ten rows or includes all tied scores.

#### AND, OR and NOT — static teaching guide

Observe how different Boolean operators retain different products.




**sql s19 — static default state**



Inputs: Operator: AND.

| Product | A: price ≤500 | B: stock >0 | Included |
| --- | --- | --- | --- |
| Laptop | false | true | false |
| Mouse | true | true | true |
| Keyboard | true | true | true |
| Thermometer | true | true | true |
| Notebook | true | false | false |




```
SELECT product_name FROM products WHERE price<=500 AND stock>0;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Sorting and tie breaking — static teaching guide

SQL result order is guaranteed only by ORDER BY.

- Stock descending — SELECT product_name,stock FROM products ORDER BY stock DESC, product_id;
- Price ascending — SELECT product_name,price FROM products ORDER BY price, product_id;
- Distinct departments — SELECT DISTINCT department_id FROM products ORDER BY department_id;



**sql s20 — static default state**



Inputs: Query: Stock descending.

Experiment **Stock descending**

Predict the result, then run the query.


```
SELECT product_name,stock FROM products ORDER BY stock DESC, product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Logical decision flow — static teaching guide

Parentheses preserve the intended business rule.

- Price at most R500?
- Out of stock OR Science?
- Both true → include
- Otherwise → exclude
**Worked query**

```sql
SELECT product_name FROM products WHERE price <= 500 AND (stock=0 OR department_id=3);
```




**sql s21 — static default state**



Inputs: Explore stage: Price at most R500?.

▶ Price at most R500?
↓
Out of stock OR Science?
↓
Both true → include
↓
Otherwise → exclude

Selected stage **Price at most R500?**


```
SELECT product_name FROM products WHERE price <= 500 AND (stock=0 OR department_id=3);
```


*Use the website SQL lesson for interactive controls and execution.*

#### Three-valued logic — static teaching guide

SQLite displays true as 1, false as 0 and unknown as NULL.

- TRUE — SELECT 5=5 AS result;
- FALSE — SELECT 5=3 AS result;
- UNKNOWN — SELECT 5=NULL AS result;
- IS NULL — SELECT NULL IS NULL AS result;



**sql s22 — static default state**



Inputs: Query: TRUE.

Experiment **TRUE**

Predict the result, then run the query.


```
SELECT 5=5 AS result;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.07 — Aggregation and grouping

<!-- sql:sql-07 -->

Aggregation converts many rows into a summary: COUNT(*) counts rows; COUNT(column) counts non-NULL values; SUM totals; AVG calculates mean; MIN and MAX find extremes. For measurements 12,14,13,11,15 mg/L, sum=65 and average=13. NULL is not zero. The mean of 80,90,NULL,70,60 is 75; replacing NULL by zero gives 60.

GROUP BY summarises each group; WHERE filters rows before grouping; HAVING filters groups after aggregation.
~~~sql
SELECT department_id,COUNT(*) AS product_count,SUM(stock) AS units,
 SUM(price*stock) AS inventory_value
FROM products GROUP BY department_id;
~~~
Values: Computing 36000, Accessories 10800, Science 2000, Unassigned 0.
~~~sql
SELECT department_id,SUM(price*stock) AS value
FROM products GROUP BY department_id HAVING SUM(price*stock)>=5000;
~~~
Weighted average price per physical unit is SUM(price*stock)/NULLIF(SUM(stock),0), whereas AVG(price) averages product rows. They answer different questions.

## Apply
Compare total stock, mean price and weighted mean. Calculate batch means from synthetic laboratory measurements, document units and report missing observations.

#### Aggregates and denominators

COUNT(*) counts rows; COUNT(column) counts non-NULL values. SUM and AVG generally ignore NULL, and SUM over no applicable values may return NULL. WHERE filters rows before grouping; HAVING filters groups after aggregation.

A report of mean sensor temperature needs both the average and the number of nonmissing readings. Keep groups with no measurements visible when the business question requires them.

#### Aggregate laboratory readings — static teaching guide

Choose COUNT, SUM, AVG, MIN or MAX on five readings.




**sql s23 — static default state**



Inputs: Function: COUNT.

S1 **12**

S2 **14**

S3 **13**

S4 **11**

S5 **15**

COUNT **5 samples**


```
SELECT COUNT(*) FROM lab_readings;
```


*Use the website SQL lesson for interactive controls and execution.*

#### GROUP BY and HAVING — static teaching guide

Change the minimum inventory value to filter grouped totals.




**sql s24 — static default state**



Inputs: Minimum inventory value: 5000.

Computing **36000**

Accessories **10800**

Science **2000**

Unassigned **0**



| Department | Value |
| --- | --- |
| Computing | 36000 |
| Accessories | 10800 |




```
SELECT COALESCE(d.department_name,'Unassigned') AS department,SUM(p.price*p.stock) AS value FROM products p LEFT JOIN departments d ON p.department_id=d.id GROUP BY p.department_id HAVING SUM(p.price*p.stock)>=5000 ORDER BY p.department_id IS NULL,p.department_id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Missing observations — static teaching guide

Compare NULL against a recorded zero.




**sql s25 — static default state**



Inputs: Third observation: NULL.

| S1 | S2 | S3 | S4 | S5 |
| --- | --- | --- | --- | --- |
| 80 | 90 | NULL | 70 | 60 |





| COUNT(*) | COUNT(mark) | SUM | AVG |
| --- | --- | --- | --- |
| 5 | 4 | 300 | 75 |




```
WITH marks(mark) AS (VALUES(80),(90),(NULL),(70),(60)) SELECT COUNT(*),COUNT(mark),SUM(mark),AVG(mark) FROM marks;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Weighted average — static teaching guide

Compare the denominator of each result.

- Per product — SELECT AVG(price) AS average_price FROM products;
- Per physical unit — SELECT SUM(price*stock)/NULLIF(SUM(stock),0) AS weighted_average FROM products;



**sql s26 — static default state**



Inputs: Query: Per product.

Experiment **Per product**

Predict the result, then run the query.


```
SELECT AVG(price) AS average_price FROM products;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.08 — SQL joins

<!-- sql:sql-08 -->

A join combines columns from related rows. Product prices and quantities sold may be stored separately. A join matches their product IDs so revenue can be calculated. Historical sales should retain the price charged, not the current catalogue price.

~~~sql
SELECT p.product_name,d.department_name
FROM products p INNER JOIN departments d ON p.department_id=d.id;
~~~
INNER keeps matching rows. LEFT retains all left rows, including unmatched records. RIGHT retains all right rows; FULL OUTER retains both sets of unmatched rows. CROSS produces every pairing. SELF joins a table to itself (employees to managers). PostgreSQL and modern SQLite support FULL OUTER JOIN; MySQL does not directly.

One customer with three orders and two contacts produces six joined rows when both tables are joined on customer ID alone. Summing order amounts after that join can double-count revenue. Aggregate at the intended grain before joining, or join to a unique dimension.

~~~sql
SELECT d.department_name,COALESCE(SUM(p.stock),0) AS units
FROM departments d LEFT JOIN products p ON p.department_id=d.id
GROUP BY d.id,d.department_name;
~~~
Books is retained with zero units. A product with NULL department does not match any department.

## Apply
Identify registered students without submissions using LEFT JOIN and IS NULL. Count submissions with COUNT(submission_id), not COUNT(*). Explain why a student with two submissions creates two joined rows.

#### Join multiplicity and unmatched keys

An inner join keeps matching pairs; a left join also preserves unmatched left rows. A condition on the right table placed in WHERE can accidentally remove those unmatched rows. Duplicate join keys multiply result pairs.

Count rows and unique source keys before and after joining. For optional active lookup rows, put the active condition in the ON clause if unmatched left rows must survive.

#### JOIN explorer — static teaching guide

Switch between INNER, LEFT, RIGHT and FULL OUTER joins.




**sql s27 — static default state**



Inputs: JOIN: INNER.

| Product | Department ID |
| --- | --- |
| Laptop | 1 |
| Mouse | 2 |
| Keyboard | 2 |
| Thermometer | 3 |
| Notebook | NULL |





| ID | Department |
| --- | --- |
| 1 | Computing |
| 2 | Accessories |
| 3 | Science |
| 4 | Books |





| Joined product | Department |
| --- | --- |
| Laptop | Computing |
| Mouse | Accessories |
| Keyboard | Accessories |
| Thermometer | Science |



Rows **4**


```
SELECT p.product_name,d.department_name FROM products p INNER JOIN departments d ON p.department_id=d.id ORDER BY p.product_id IS NULL,p.product_id,d.id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Join cardinality — static teaching guide

Change the number of orders and contacts; see the multiplication effect.




**sql s28 — static default state**



Inputs: Orders: 3; Contacts: 2.

| Order | Contact | Revenue |
| --- | --- | --- |
| Order 1 | Contact 1 | 100 |
| Order 1 | Contact 2 | 100 |
| Order 2 | Contact 1 | 100 |
| Order 2 | Contact 2 | 100 |
| Order 3 | Contact 1 | 100 |
| Order 3 | Contact 2 | 100 |



Joined rows **6**

Actual revenue **300**

Repeated revenue **600**


*Use the website SQL lesson for interactive controls and execution.*

#### Unmatched records — static teaching guide

Verify which side retains unmatched rows.

- Products without departments — SELECT p.product_name FROM products p LEFT JOIN departments d ON p.department_id=d.id WHERE d.id IS NULL;
- Departments without products — SELECT d.department_name FROM departments d LEFT JOIN products p ON p.department_id=d.id WHERE p.product_id IS NULL;
- Every pairing — SELECT COUNT(*) AS pairs FROM products CROSS JOIN departments;



**sql s29 — static default state**



Inputs: Query: Products without departments.

Experiment **Products without departments**

Predict the result, then run the query.


```
SELECT p.product_name FROM products p LEFT JOIN departments d ON p.department_id=d.id WHERE d.id IS NULL;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.09 — UNION and set operations

<!-- sql:sql-09 -->

JOIN combines columns using relationships. UNION and UNION ALL append compatible result rows. UNION removes identical result rows; UNION ALL keeps duplicates. INTERSECT returns shared rows and EXCEPT returns left-side rows absent from the right. Both queries need the same number of compatible columns. Use IDs rather than names to identify a person reliably.

~~~sql
SELECT student_name FROM python_class
UNION ALL
SELECT student_name FROM sql_class;
~~~
Python class: Ayanda, Sam, Lerato. SQL class: Sam, Nandi, Mika. UNION produces five distinct names, UNION ALL six rows; INTERSECT returns Sam; EXCEPT returns Ayanda and Lerato. SQL does not guarantee ordering without ORDER BY.

## Apply
Combine two monthly transaction tables containing overlapping IDs. Determine whether duplicates are legitimate purchases or duplicate ingestion. Use INTERSECT to find overlaps and EXCEPT for missing IDs.

#### Set operations versus row multiplicity

UNION removes duplicate result rows while UNION ALL preserves them. INTERSECT finds common distinct rows and EXCEPT finds distinct rows present only in the first result. Column count, ordering and compatible values matter.

Combine daily order events with UNION ALL when each event should be retained; use a stable event identifier and a separate deduplication rule if ingestion duplicates are possible.

#### Set operations — static teaching guide

Compare UNION, UNION ALL, INTERSECT and EXCEPT.




**sql s30 — static default state**



Inputs: Set operation: UNION.

| Python | SQL |
| --- | --- |
| Ayanda | Sam |
| Sam | Nandi |
| Lerato | Mika |





| Result |
| --- |
| Ayanda |
| Lerato |
| Mika |
| Nandi |
| Sam |




```
SELECT student_name FROM python_class UNION SELECT student_name FROM sql_class ORDER BY student_name;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Horizontal versus vertical integration — static teaching guide

Choose the operation based on the question.

- JOIN — Match related records and combine columns — Key-based integration
- UNION ALL — Append compatible rows — Monthly files
- UNION — Append then remove identical rows — Distinct results



**sql s31 — static default state**



Inputs: Choose: JOIN.

JOIN
↓
Match related records and combine columns
↓
Key-based integration


*Use the website SQL lesson for interactive controls and execution.*

## 07.10 — Subqueries and nested queries

<!-- sql:sql-10 -->

A subquery is a query placed inside another SQL statement. Solve the inner problem before the outer problem. The average price of 12000,180,450,250,60 is 2588. Only Laptop is above that average.

~~~sql
SELECT product_name,price FROM products
WHERE price > (SELECT AVG(price) FROM products);
~~~
This is non-correlated: the inner query is independent. A correlated subquery uses the outer record, for example:
~~~sql
SELECT p.product_name,p.price FROM products p
WHERE p.price > (SELECT AVG(p2.price) FROM products p2
 WHERE p2.department_id=p.department_id);
~~~
Keyboard is above its department average of 315. NULL department keys do not match through equality.

EXISTS checks whether a subquery returns at least one row. NOT EXISTS finds records without related information.
~~~sql
SELECT department_name FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM products p WHERE p.department_id=d.id);
~~~
Returns Books. NOT EXISTS avoids some NULL-related problems with NOT IN.

## Apply
Find above-average products, above-department-average products, departments with products and departments without products. Compare the queries and verify manually.

#### Correlated subqueries and missing values

A correlated subquery refers to values from the outer query. EXISTS tests whether a matching row exists and avoids multiplying outer rows. NOT IN can evaluate to unknown if its list contains NULL; NOT EXISTS is often safer for an anti-join.

Find departments without active participants using NOT EXISTS with the matching department key. Test an empty participant table and a participant whose department is missing.

#### Nested query explorer — static teaching guide

Choose AVG, MIN or MAX for the inner query.




**sql s32 — static default state**



Inputs: Inner function: AVG.

Inner query threshold (R) **2588**

Laptop **12000**

Mouse **180**

Keyboard **450**

Thermometer **250**

Notebook **60**



| Above threshold | Price (R) |
| --- | --- |
| Laptop | 12000 |




```
SELECT product_name,price FROM products WHERE price>(SELECT AVG(price) FROM products) ORDER BY product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

#### EXISTS and NOT EXISTS — static teaching guide

Check existence without returning unnecessary columns.

- Departments with products — SELECT department_name FROM departments d WHERE EXISTS (SELECT 1 FROM products p WHERE p.department_id=d.id) ORDER BY d.id;
- Departments without products — SELECT department_name FROM departments d WHERE NOT EXISTS (SELECT 1 FROM products p WHERE p.department_id=d.id);
- Above department average — SELECT product_name FROM products p WHERE price>(SELECT AVG(price) FROM products q WHERE q.department_id=p.department_id);



**sql s33 — static default state**



Inputs: Query: Departments with products.

Experiment **Departments with products**

Predict the result, then run the query.


```
SELECT department_name FROM departments d WHERE EXISTS (SELECT 1 FROM products p WHERE p.department_id=d.id) ORDER BY d.id;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.11 — String, numerical and date functions

<!-- sql:sql-11 -->

Raw records may contain inconsistent names and formats. TRIM removes surrounding spaces, LOWER/UPPER change case, LENGTH counts characters and REPLACE substitutes text. SUBSTR extracts text. ROUND controls precision, ABS calculates absolute value, POWER and SQRT are available in supporting engines. COALESCE chooses the first non-NULL value; NULLIF returns NULL if arguments match.

~~~sql
SELECT LOWER(TRIM(' DATA SCIENCE '));
SELECT ROUND(36.726,2), ABS(36.72-37);
SELECT strftime('%Y-%m','2027-03-18');
~~~
SQLite uses strftime for dates; PostgreSQL supports EXTRACT(YEAR FROM sale_date). A date stored as text should use a consistent ISO format. LOWER and TRIM alone cannot merge 'datascience' and 'data science'; apply a documented business rule.

~~~sql
SELECT CASE
 WHEN LOWER(TRIM(department)) IN ('datascience','data science') THEN 'Data Science'
 WHEN LOWER(TRIM(department))='cloud' THEN 'Cloud'
 ELSE 'Needs review' END AS clean_department
FROM participants;
~~~
CASE returns different values depending on a condition, like Python if/elif/else. Missing marks should be explicitly handled before classifying pass/fail.

## Apply
Standardise names, decimal readings and dates from fictional branches. Compare raw and cleaned values. Preserve original data and document each transformation.

## Concatenation and missing text

Concatenation means joining text together, like combining a first name and surname into a single display label. In SQLite and PostgreSQL use the || operator; MySQL normally uses CONCAT(). These are not identical across engines. CONCAT in PostgreSQL ignores NULL arguments, while MySQL CONCAT returns NULL if any argument is NULL. SQLite's || produces NULL if either operand is NULL.

~~~sql
SELECT 'Ayanda' || ' ' || 'Dlamini' AS full_name;
SELECT 'Ayanda' || ' ' || NULL AS missing_name;
SELECT TRIM('Ayanda' || ' ' || COALESCE(NULL,'')) AS display_name;
~~~
Expected: Ayanda Dlamini, NULL, Ayanda. COALESCE supplies a display fallback, not proof that a missing value is known. Avoid inventing personal data. An empty string and NULL mean different things. Use CASE to choose a display label when both names are absent.

~~~sql
SELECT product_name || ' — R' || CAST(price AS TEXT) AS label
FROM products ORDER BY product_id;
~~~
Concatenating display values is appropriate; concatenating user input into executable SQL is not. Use bound parameters for that.

**Technical application:** Create synthetic customer names, join the text with a space, handle missing surnames and produce a human-readable inventory label. Verify all five product labels.

#### Explicit text, date and number semantics

Functions can standardize presentation without establishing that source data is correct. TRIM removes surrounding spaces, but canonical category mapping is a separate business rule. SQLite dates are commonly stored as ISO text or numeric timestamps; document timezone and units.

A malformed date should be flagged before calculating elapsed days. Use explicit formats and do not silently convert an invalid value into a valid-looking default.

#### Text standardisation — static teaching guide

Choose TRIM, UPPER, LOWER or LENGTH and change the input.




**sql s34 — static default state**



Inputs: Text:   Data Science  ; Function: TRIM.

"  Data Science  "
↓
TRIM
↓
"Data Science"



```
SELECT TRIM('  Data Science  ');
```


*Use the website SQL lesson for interactive controls and execution.*

#### Date extraction — static teaching guide

Choose a date and inspect year, month and day.




**sql s35 — static default state**



Inputs: Date: 2027-03-18.

| Year | Month | Day |
| --- | --- | --- |
| 2027 | 03 | 18 |




```
SELECT strftime('%Y','2027-03-18') AS year, strftime('%m','2027-03-18') AS month, strftime('%d','2027-03-18') AS day;
```


*Use the website SQL lesson for interactive controls and execution.*

#### CASE classification — static teaching guide

Change a mark to observe the illustrative classification.




**sql s36 — static default state**



Inputs: Mark (%): 72.

Mark **72**

Illustrative classification **Pass**


```
SELECT CASE WHEN 72>=75 THEN 'Distinction' WHEN 72>=50 THEN 'Pass' ELSE 'Fail' END;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Data cleaning pipeline — static teaching guide

Do not treat unknown categories as valid without review.

- Raw — SELECT * FROM participants;
- Trim and lowercase — SELECT LOWER(TRIM(department)) FROM participants;
- Map aliases — SELECT CASE WHEN LOWER(TRIM(department)) IN ('datascience','data science') THEN 'Data Science' WHEN LOWER(TRIM(department))='cloud' THEN 'Cloud' ELSE 'Needs review' END FROM participants;



**sql s37 — static default state**



Inputs: Query: Raw.

Experiment **Raw**

Predict the result, then run the query.


```
SELECT * FROM participants;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Concatenation and NULL — static teaching guide

Change the first name, last name and missing-value policy; compare the output.




**sql s50 — static default state**



Inputs: First name: Ayanda; Surname: Dlamini; Surname value: Present; Missing value policy: Keep NULL.

| First name | Surname |
| --- | --- |
| Ayanda | Dlamini |



Join with a space
↓
"Ayanda Dlamini"



```
SELECT 'Ayanda' || ' ' || 'Dlamini' AS full_name;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Display label construction — static teaching guide

Run the examples in SQLite and inspect the actual result.

- Product labels — SELECT product_name  —  —  ' — R'  —  —  CAST(price AS TEXT) AS label FROM products ORDER BY product_id;
- Missing value — SELECT 'Ayanda'  —  —  ' '  —  —  NULL AS name;
- Fallback — SELECT TRIM('Ayanda'  —  —  ' '  —  —  COALESCE(NULL,'')) AS name;



**sql s51 — static default state**



Inputs: Query: Product labels.

Experiment **Product labels**

Predict the result, then run the query.


```
SELECT product_name || ' — R' || CAST(price AS TEXT) AS label FROM products ORDER BY product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.12 — Views, temporary tables and CTEs

<!-- sql:sql-12 -->

A regular view stores a named query definition, not a separate copy of its rows. A temporary table stores intermediate records, usually for a connection/session. A common table expression (CTE) names a result within one statement. These tools help break a large analytical question into manageable steps.

~~~sql
CREATE VIEW available_products AS
SELECT product_name,price,stock FROM products WHERE stock>0;
SELECT * FROM available_products WHERE price<=500;
CREATE TEMP TABLE high_value_stock AS
SELECT * FROM products WHERE price*stock>=5000;
WITH summary AS (
 SELECT department_id,SUM(price*stock) AS value FROM products GROUP BY department_id
)
SELECT * FROM summary WHERE value>=5000;
~~~
The CTE returns Computing 36000 and Accessories 10800. Appropriate permissions on views in a server DBMS can expose only needed fields; SQLite itself has no per-user SQL permission system. Temporary tables are useful for intermediates reused within a session; CTEs clarify a single query.

## Apply
Solve the same problem using a subquery, CTE and temporary table. Explain each lifetime. Create a view of available affordable products.

#### Reusable query stages

A CTE is scoped to a statement and helps name intermediate transformations. A view stores a query definition, not necessarily a materialized result. Temporary tables are session-scoped and may hold intermediate data for repeated operations.

Separate raw filtering, aggregation and final selection into named stages. Inspect intermediate counts to locate an incorrect denominator.

#### Views — static teaching guide

Create the view first, then retrieve its result.

- Create view — CREATE VIEW IF NOT EXISTS available_products AS SELECT product_name,price,stock FROM products WHERE stock>0;
- Query view — SELECT * FROM available_products WHERE price<=500;



**sql s38 — static default state**



Inputs: Query: Create view.

Experiment **Create view**

Predict the result, then run the query.


```
CREATE VIEW IF NOT EXISTS available_products AS SELECT product_name,price,stock FROM products WHERE stock>0;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Temporary tables — static teaching guide

Reset clears the practice session.

- Create temporary table — CREATE TEMP TABLE IF NOT EXISTS high_value_stock AS SELECT * FROM products WHERE price*stock>=5000;
- Inspect intermediate — SELECT * FROM high_value_stock;



**sql s39 — static default state**



Inputs: Query: Create temporary table.

Experiment **Create temporary table**

Predict the result, then run the query.


```
CREATE TEMP TABLE IF NOT EXISTS high_value_stock AS SELECT * FROM products WHERE price*stock>=5000;
```


*Use the website SQL lesson for interactive controls and execution.*

#### CTE analytical stages — static teaching guide

A CTE names the intermediate within one statement.

- Raw products
- Group inventory value
- Filter qualifying departments
- Final report
**Worked query**

```sql
WITH summary AS (SELECT department_id,SUM(price*stock) AS value FROM products GROUP BY department_id) SELECT * FROM summary WHERE value>=5000;
```




**sql s40 — static default state**



Inputs: Explore stage: Raw products.

▶ Raw products
↓
Group inventory value
↓
Filter qualifying departments
↓
Final report

Selected stage **Raw products**


```
WITH summary AS (SELECT department_id,SUM(price*stock) AS value FROM products GROUP BY department_id) SELECT * FROM summary WHERE value>=5000;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.13 — Indexing and query optimisation

<!-- sql:sql-13 -->

An index is an organised data structure that helps a database locate matching records without always scanning every row. Think of a textbook index. An illustrative tree with fan-out 100 has about ceil(log base 100 of N) levels; this is not a benchmark. Actual speed depends on storage, selectivity, caching and query planner. Indexes consume storage and add write maintenance; a scan can be faster for small tables.

~~~sql
CREATE TABLE measurements(id INTEGER PRIMARY KEY,batch_id INTEGER,reading REAL);
WITH RECURSIVE numbers(n) AS (
 SELECT 1 UNION ALL SELECT n+1 FROM numbers WHERE n<10000
)
INSERT INTO measurements SELECT n,n%100,20+(n%50)/10.0 FROM numbers;
EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;
CREATE INDEX idx_measurements_batch ON measurements(batch_id);
EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;
~~~
The typical SQLite plan changes from SCAN to SEARCH USING INDEX. Run Explain on a single SELECT to inspect the actual plan. PostgreSQL provides EXPLAIN and EXPLAIN ANALYZE; the latter executes the query. Retrieve necessary columns, use suitable indexes, verify join conditions, measure repeated trials and compare composite indexes.

## Apply
Record before/after plans and repeated timings using a local SQLite file. Explain the difference between measured results and conceptual estimates.

#### Indexes and evidence of performance

Indexes can speed selective lookup, sorting or joins, but add storage and write-maintenance cost. Composite-index column order matters for matching query patterns. A planner may choose a scan even when an index exists.

Use EXPLAIN QUERY PLAN and repeated, comparable timings on realistic data. Verify that the indexed and unindexed queries return the same rows; a faster wrong answer is not an improvement.

#### Index search tree — static teaching guide

Compare sequential scanning to an illustrative tree search.




**sql s41 — static default state**



Inputs: Search: Sequential scan.

Inspect row 1
↓
Inspect row 2
↓
...
↓
Find target 875

Model **Sequential**


```
EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Search cost comparison — static teaching guide

Change database size and compare conceptual search costs.




**sql s42 — static default state**



Inputs: Rows: 10000.

Worst-case linear scan **10000**

Idealised tree levels (fan-out 100) **2**


```
EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Execution plan experiment — static teaching guide

Use actual returned query plans, not invented timings.

- Before index — EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;
- Create index — CREATE INDEX IF NOT EXISTS idx_measurements_batch ON measurements(batch_id);
- After index — EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;



**sql s43 — static default state**



Inputs: Query: Before index.

Experiment **Before index**

Predict the result, then run the query.


```
EXPLAIN QUERY PLAN SELECT * FROM measurements WHERE batch_id=42;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.14 — SQL troubleshooting

<!-- sql:sql-14 -->

Troubleshooting means reading the error, inspecting table and column names, checking syntax, testing individual sections, then verifying actual rows. A syntax error violates grammar, a runtime error occurs during execution and a logical error may return incorrect results without an error.

~~~sql
PRAGMA table_info(products);
PRAGMA index_list(products);
PRAGMA foreign_key_list(products);
~~~
The restricted browser runtime permits these inspection commands, but blocks many administrative PRAGMAs (including changing foreign_keys and integrity_check). On a trusted local SQLite file, PRAGMA integrity_check can inspect integrity.

Examples: SELEC is a typo; product is not product_name; stock=NULL is wrong; SUM in WHERE should be a grouped HAVING condition; CROSS JOIN may unintentionally multiply rows. An average over stock>0 excludes zero-stock products. Always test the business meaning.

Use parameterised queries with Python, not string concatenation:
~~~python
cursor.execute("SELECT * FROM products WHERE product_id = ?", (product_id,))
~~~
This separates the instruction from its value and helps prevent SQL injection. Never run learner queries against BIH production.

## Apply
For each incorrect statement, submit the original query, correction, explanation and actual output.

## Parameterised queries

A parameter is a value supplied separately from the SQL instruction. Think of an order form: the printed form stays the same, while each customer supplies a different value. The database receives the SQL template and bound values separately. The placeholder is not enclosed in quotes.

~~~python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT)")
db.executemany("INSERT INTO customers VALUES (?,?)", [(1,"Ayanda"),(2,"O'Brien")])
name = "O'Brien"
rows = db.execute("SELECT id,name FROM customers WHERE name = ?", (name,)).fetchall()
print(rows)  # [(2, "O'Brien")]
db.close()
~~~
The comma in (name,) creates a one-element tuple. Multiple placeholders require the same number of values. A named SQLite parameter uses :name with a dictionary. Driver syntax differs: psycopg uses %s for value placeholders, but never Python string formatting. Binding values does not bind table names or column names; choose identifiers from a fixed allowlist.

~~~python
rows = db.execute(
    "SELECT id,name FROM customers WHERE id >= ? AND name = ?",
    (1,"O'Brien")
).fetchall()
~~~
Run this before closing the connection. Test a matching name, unknown name, empty string and a name containing an apostrophe. Treat every input as data. Parameter binding protects the query structure; it does not replace authorisation or input validation.

**Technical application:** Build a small fictional inventory search using parameterised price and stock conditions, and verify it with two different parameter sets in the Python laboratory.

#### Debug query stages and preserve data

Distinguish syntax errors, schema errors and logically incorrect results. Test a small SELECT and expand clauses gradually; compare intermediate counts and expected rows. Use transactions and a practice database for destructive changes.

If a join yields twice the expected total, inspect duplicate join keys before applying DISTINCT. DISTINCT may hide a real multiplicity error.

#### SQL debugging explorer — static teaching guide

Choose an error, predict the correction, then reveal it.




**sql s44 — static default state**



Inputs: Problem: Task 1.

```
SELEC product_name FROM products;
```



Reveal correction


```
SELECT product_name FROM products;
```


Keyword spelling.



```
SELECT product_name FROM products;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Bound parameter explorer — static teaching guide

Observe the fixed SQL template and the separately supplied value.




**sql s52 — static default state**



Inputs: Search value: O'Brien.

Fixed template: SELECT id,name FROM customers WHERE name = ?
↓
Bound value: "O'Brien"
↓
SQLite driver binds the value separately



| ID | Name |
| --- | --- |
| 2 | O'Brien |



Illustrative result. Execute the actual parameterised query in the Python laboratory.


*Use the website SQL lesson for interactive controls and execution.*

#### Parameter binding workflow — static teaching guide

The query structure does not change when the value changes.

- User provides a value
- Application validates the value
- Driver binds it to a placeholder
- Database executes the fixed query



**sql s53 — static default state**



Inputs: Explore stage: User provides a value.

▶ User provides a value
↓
Application validates the value
↓
Driver binds it to a placeholder
↓
Database executes the fixed query

Selected stage **User provides a value**


*Use the website SQL lesson for interactive controls and execution.*

## 07.15 — Python, Pandas and SQL integration

<!-- sql:sql-15 -->

SQL retrieves and summarises data; Pandas transforms and analyses labelled data; Matplotlib visualises it. Push suitable filters and aggregation into SQL instead of unnecessarily transferring all rows.
~~~python
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE sales(department TEXT,revenue REAL)")
connection.executemany("INSERT INTO sales VALUES (?,?)",[
 ("Computing",12000),("Computing",24000),("Accessories",1800),
 ("Accessories",2700),("Science",750)])
df = pd.read_sql_query("SELECT department,SUM(revenue) AS total FROM sales GROUP BY department",connection)
print(df)
df.plot(kind="bar",x="department",y="total",legend=False)
plt.ylabel("Revenue (R)")
plt.tight_layout()
plt.show()
connection.close()
~~~
Totals: Computing 36000, Accessories 4500, Science 750. Use Python Studio for this Python program, SQL Studio for raw SQL. For a local laboratory.db created in the index lesson, use pd.read_sql_query with params=(10,20,30,40,42) and WHERE batch_id IN (?,?,?,?,?). Group by batch_id and aggregate count, mean and std. Generated data are constant within each batch; real readings vary.

Window functions retain individual rows while computing group statistics, unlike GROUP BY.
~~~sql
SELECT product_name,price,AVG(price) OVER(PARTITION BY department_id) AS department_average
FROM products;
~~~
ROW_NUMBER assigns sequential numbers; RANK permits gaps after ties; DENSE_RANK does not; LAG and LEAD access adjacent rows; SUM OVER calculates running or partition totals. Supply ORDER BY for meaningful rank or time sequence. These extend introductory SQL rather than claiming official exam requirements.

## Apply
Extract a dataset, calculate grouped statistics, plot the results and document assumptions. Data analysts report KPIs; scientists extract features; engineers build pipelines; developers support applications.

#### Bound parameters and type-aware transfer

Pass values through database-driver parameters rather than interpolating strings into SQL. Parameters represent values, not table or column names. Check inferred pandas dtypes and missing-value representation after reading a query result.

When importing customer IDs, preserve their identity representation. Test a name containing an apostrophe, an empty result and a NULL numeric column.

#### Database to dashboard — static teaching guide

Each stage has a distinct role.

- Relational database
- SQL filters and aggregates
- Pandas DataFrame
- Matplotlib chart
**Worked query**

```sql
SELECT department,SUM(revenue) AS total FROM sales GROUP BY department ORDER BY department;
```




**sql s45 — static default state**



Inputs: Explore stage: Relational database.

▶ Relational database
↓
SQL filters and aggregates
↓
Pandas DataFrame
↓
Matplotlib chart

Selected stage **Relational database**


```
SELECT department,SUM(revenue) AS total FROM sales GROUP BY department ORDER BY department;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Window functions and ranking — static teaching guide

Compare row counts and window partitions.

- Group average retained on rows — SELECT product_name,price,AVG(price) OVER(PARTITION BY department_id) AS department_average FROM products ORDER BY product_id;
- Ranking — SELECT product_name,price,DENSE_RANK() OVER(ORDER BY price DESC) AS price_rank FROM products ORDER BY price DESC;
- Running total — SELECT product_name, SUM(stock) OVER(ORDER BY product_id) AS running_units FROM products ORDER BY product_id;



**sql s46 — static default state**



Inputs: Query: Group average retained on rows.

Experiment **Group average retained on rows**

Predict the result, then run the query.


```
SELECT product_name,price,AVG(price) OVER(PARTITION BY department_id) AS department_average FROM products ORDER BY product_id;
```


*Use the website SQL lesson for interactive controls and execution.*

## 07.16 — Integrated SQL analytical project

<!-- sql:sql-16 -->

## BIH Retail Intelligence System
Act as a junior analyst for a fictional South African retailer. Management needs branch revenue, popular products, returning customers and stock alerts. Create a reproducible synthetic dataset using a fixed seed: 250 customers, 100 products, 8 departments, 5 branches, 15 suppliers, 1000 orders and 3000 order items. Use integer cents for exact money and store unit price at sale time. Define customer, order, product, branch, supplier and order-item keys; connect orders to customers and items to orders/products.

Revenue = quantity × unit_price. Average order value = total revenue / distinct orders. Returning customer rate = customers with more than one order / purchasing customers. Define the time window. Do not multiply revenue by joining to unrelated many-side records. Stock replenishment point = daily demand × lead time + safety stock; it is an illustrative rule, not a guarantee.

~~~sql
SELECT product_name,stock FROM inventory
WHERE stock<=daily_demand*lead_time_days+safety_stock;
~~~
For demand 20/day, lead time 4 days and safety stock 15, the point is 95. Current stock 90 is below it. In practice account for incoming stock, variability and service levels.

## Deliverables
ERD, schema, data dictionary, reproducible data generation, cleaning and validation, at least 20 analytical SQL queries, query plans and index comparisons, Python analysis, at least five charts, README, technical report and independent defence. Explain decisions and modify a query independently. Ask: Which branch generates most revenue? Which products sell most frequently? Which customers stopped purchasing? Which departments have low turnover? Which products require replenishment?

The illustrative dashboard uses fictional revenue R125000, 500 orders, average order value R250 and returning customers 38%; monthly revenue 14000,17000,19000,22000,25000,28000. These demonstration figures are not the generated project dataset. This optional project supplements the official capstone, not replaces it.

## Slowly changing dimensions (SCD)

A slowly changing dimension records descriptive information that changes over time, such as a customer's city or a product's category. A business may want past sales reported using the city at the time of purchase, not today's city.

Type 0 retains the original value. Type 1 overwrites the old value (no history). Type 2 creates a new dimension version with a new surrogate key and validity period (full history). Type 3 keeps limited previous values in extra columns. Type 2 is important when reports must preserve historical context.

Customer C001 lived in Durban before 2027-07-01, then moved to Pretoria. Type 1 would show Pretoria for all sales. Type 2 stores key 1 for Durban valid from 2027-01-01 until 2027-07-01 (exclusive) and key 2 for Pretoria from 2027-07-01 onward. Facts store the key of the version valid when the event happened.

~~~sql
SELECT f.sale_date,d.city,f.revenue_cents
FROM dw_customer_sales f JOIN dw_customer_history d
ON f.customer_key=d.customer_key
ORDER BY f.sale_date;
~~~
A lookup at load time uses event_date >= valid_from AND (valid_to IS NULL OR event_date < valid_to). Validity intervals are half-open: the end date belongs to the next version. Avoid overlaps and multiple current versions; close the old version and insert the new one atomically. Preserve existing facts.

**Technical application:** Compare historical revenue by city under Types 1 and 2, then create a Type 2 change for a fictional customer in a transaction. Validate one current version, non-overlapping intervals and correct fact keys.

#### Historical dimensions and integrated reconciliation

A fact table records events at a declared grain. A slowly changing dimension can preserve versions with non-overlapping effective date ranges. Historical facts must join to the dimension version valid at event time rather than the latest version.

A customer who moves cities should not cause an earlier sale to change its original city in a historical report. Reconcile fact counts and monetary totals before and after the dimensional join.

#### Retail database architecture — static teaching guide

Use primary/foreign keys and retain transaction prices.

- Customers → Orders
- Products → Order items
- Branches → Orders
- Suppliers → Products
- Queries → analytical report



**sql s47 — static default state**



Inputs: Explore stage: Customers → Orders.

▶ Customers → Orders
↓
Products → Order items
↓
Branches → Orders
↓
Suppliers → Products
↓
Queries → analytical report

Selected stage **Customers → Orders**


*Use the website SQL lesson for interactive controls and execution.*

#### Retail analytics dashboard — static teaching guide

Fictional demonstration dashboard, not live business data.

**Worked query**

```sql
SELECT department,SUM(revenue) AS total FROM sales GROUP BY department;
```




**sql s48 — static default state**



Inputs: View: Revenue by department.

Fictional revenue **R41,250**

Transactions **5**

Average transaction **R8,250**

Accessories **4500**

Computing **36000**

Science **750**



| Department | Revenue (R) |
| --- | --- |
| Accessories | 4500 |
| Computing | 36000 |
| Science | 750 |




```
SELECT department,SUM(revenue) AS total_revenue FROM sales GROUP BY department ORDER BY department;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Stock replenishment intelligence — static teaching guide

Experiment with demand, lead time, safety stock and current stock.




**sql s49 — static default state**



Inputs: Daily demand: 20; Lead time (days): 4; Safety stock: 15; Current stock: 90.

Current stock **90**

Reorder point **95**

Reorder point **95**

Decision **Reorder recommended**


```
SELECT 90 AS stock, 20*4+15 AS reorder_point;
```


*Use the website SQL lesson for interactive controls and execution.*

#### Slowly changing dimension timeline — static teaching guide

Switch Type 0, 1, 2 and 3 and inspect the impact on history.




**sql s58 — static default state**



Inputs: History policy: Type 0: retain original.

2027-01-01: Durban
↓
2027-07-01: move to Pretoria



| Customer | Stored city |
| --- | --- |
| C001 | Durban |



Revenue attributed to Durban **111000**


*Use the website SQL lesson for interactive controls and execution.*

#### Historical revenue attribution — static teaching guide

Compare current and historical reporting, including the boundary date.

- Type 1 current city — SELECT 'Pretoria' AS city,SUM(revenue_cents) AS cents FROM dw_customer_sales;
- Type 2 historical city — SELECT d.city,SUM(f.revenue_cents) AS cents FROM dw_customer_sales f JOIN dw_customer_history d ON f.customer_key=d.customer_key GROUP BY d.city ORDER BY d.city;
- As-of lookup — SELECT customer_key,city FROM dw_customer_history WHERE customer_id='C001' AND '2027-07-01'>=valid_from AND (valid_to IS NULL OR '2027-07-01'<valid_to);



**sql s59 — static default state**



Inputs: Query: Type 1 current city.

Experiment **Type 1 current city**

Predict the result, then run the query.


```
SELECT 'Pretoria' AS city,SUM(revenue_cents) AS cents FROM dw_customer_sales;
```


*Use the website SQL lesson for interactive controls and execution.*
