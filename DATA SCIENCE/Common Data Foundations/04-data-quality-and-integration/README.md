# Module 04 — Data Quality and Integration

> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.

[Course contents](../README.md)

## Lab 20 learning notes — Detecting data-quality problems

<!-- unit:lab-20 -->

#### Detect problems before deciding how to clean

A data-quality check identifies values that violate a stated rule. Detection and correction are separate decisions. An unusual value is not automatically an error.

##### Define a valid range

A percentage battery reading should be between 0 and 100 inclusive.

##### Flag failures

A value of 110 violates that rule. Keep the original value and record the reason.

##### Separate missing and invalid

None means there is no recorded measurement. It is different from a numeric value outside the valid range.

##### Do not repair without evidence

Clamping 110 to 100 hides the failure. Investigate the device or source first.

**Worked example**

```python
readings = [0, 75, 110, -4, 100, None]
for value in readings:
    if value is None:
        print("Missing")
    elif not 0 <= value <= 100:
        print("Invalid:", value)
```

**Output**

```text
Invalid: 110
Invalid: -4
Missing
```

**Apply your understanding:** Specify a range for a different measurement and give examples at both boundaries, outside the range and missing.

### Data cleaning

<!-- lesson:v4-04-data-cleaning -->

#### Module 04 — Data cleaning

Data cleaning means identifying and appropriately handling errors, inconsistencies, missingness and duplicates. Reliable analysis depends on reliable inputs. Validity is not the same as accuracy: a recorded attendance of 80% is in range, but could be incorrect if actual attendance was 90%.



| Dimension | Meaning | Example problem |
| --- | --- | --- |
| Accuracy | Correctly represents reality | Wrong address |
| Completeness | Required values present | Missing transaction amount |
| Consistency | Common conventions | Cloud vs CLOUD |
| Validity | Satisfies rules | Attendance of 105% |
| Uniqueness | No inappropriate duplication | Repeated participant |
| Timeliness | Sufficiently current | Old inventory count |



###### Cleaning workflow — static default state

Advance through the five stages.

Inputs: Stage: 1 (range 1–5)

Detect  Document  Decide  Transform  Validate
Find issues

Detect → Document → Decide → Transform → Validate. Preserve the raw data.

#### Measure quality across different dimensions

Completeness measures presence, validity measures compliance with declared rules, uniqueness measures duplicate identity, and consistency measures agreement between related fields. Accuracy needs comparison with an independent trusted source; internal checks alone cannot prove it.

A valid date may be inaccurate if it was recorded on the wrong day. Maintain separate flags and document the source used for verification.

## Lab 21 learning notes — Handling missing values

<!-- unit:lab-21 -->

### Missing values

<!-- lesson:v4-04-missing-values -->

##### 4.1 Missing values

Missing means unavailable or absent; it does not automatically mean zero. A failed rainfall sensor does not establish zero rainfall. Pandas represents missing values using NaN, NaT or pd.NA depending on the type.



```python
import pandas as pd
marks = pd.Series([80,90,None,70,60])
print(marks.isna().sum())  # 1
print(marks.mean())       # 75.0
print(marks.fillna(0).mean())  # 60.0
print(marks.dropna().mean())   # 75.0
print(marks.fillna(marks.mean()).mean())  # 75.0, but changes distribution
```



###### Missing values — static default state

Compare how treatments affect the mean.

Inputs: Treatment: Retain (options: Retain, Remove, Replace with zero, Replace with mean)

80  90  NA  70  60

75
Mean of numeric values Original observations: 4 of 5; rows after treatment: 5; numeric values used: 4

Imputation estimates values, so justify and document it. In the BIH lab retain missing attendance and project counts unless reliable values are available.

###### Missing values: decide what the absence means

Missing values have different causes: an unanswered survey, a failed sensor, or an invalid conversion. The correct treatment depends on the question and source. Record the number missing and the denominator of each statistic.

**Worked example 1 — Education.** [80, None, 60] has observed mean 70. Replacing None with zero gives about 46.67, without evidence of a zero mark.

**Worked example 2 — Retail.** A missing customer ID may still allow analysis of product quantities; it cannot identify a unique customer.

**Worked example 3 — Weather.** A sensor failure creates a gap. For time-series analysis, deleting the row may hide that a timestamp is missing; retaining it can preserve the sequence.

**Common mistake:** Mean imputation is not recovery of a real value. It can reduce apparent variability and distort relationships.

#### Missingness and sensitivity

Missing values can arise because a measurement was never collected, a sensor failed, or a participant did not respond. The cause matters because the observed records may differ systematically from the missing ones. Removing all incomplete records can change the population represented by an analysis.

Compare plausible treatments rather than automatically filling every missing value. Record how many values were originally missing, how many were used and what the treatment did to the result. Replacing missing values with the observed mean can reduce apparent variation and does not recover the actual observations.

```python
import pandas as pd
x = pd.Series([4, None, 8, 12])
print(x.count(), x.mean())
print(x.fillna(0).mean())
print(x.fillna(x.mean()).mean())
```

**Output**

```text
3 8.0
6.0
8.0
```

## Lab 22 learning notes — Handling duplicates

<!-- unit:lab-22 -->

### Duplicates and inconsistent categories

<!-- lesson:v4-04-duplicates-and-inconsistent-categories -->

##### 4.2 Duplicates and inconsistent categories



```python
records = pd.DataFrame({"id":[1,2,2,3],"name":["Ayanda","Sam","Sam","Nandi"]})
print(records.duplicated().sum())  # 1
cleaned = records.drop_duplicates().copy()
```



###### Duplicate records — static default state

Compare counts with and without exact duplicates.

Inputs: Deduplicate: No (options: No, Yes)


| ID | Name | Projects |
| --- | --- | --- |
| 1 | Ayanda | 2 |
| 2 | Sam | 3 |
| 2 | Sam | 3 |
| 3 | Nandi | 4 |


4
Rows
12
Total projects

Two transactions by the same customer are not automatically duplicates. Investigate the grain and keys. Conflicting records with the same participant ID require investigation.



```python
aliases = {"data science":"Data Science", "datascience":"Data Science",
           "networking":"Networking", "cloud":"Cloud"}
value = " DataScience "
print(aliases.get(value.strip().lower()))  # Data Science
```



###### Normalise a department name — static default state

Try recognised aliases and unknown values.

Inputs: Raw text:  DataScience


| Step | Value |
| --- | --- |
| Original | " DataScience " |
| Strip | "DataScience" |
| Lowercase | "datascience" |
| Map alias | Data Science |



###### Duplicates and labels: preserve legitimate observations

An exact duplicate repeats all the relevant fields. A duplicate key repeats a supposed unique identifier and may represent conflicting values. The treatment depends on the grain.

**Worked example 1 — BIH.** Two identical rows for participant ID 5 can be removed under the stated lab rule.

**Worked example 2 — Retail.** Two purchases by customer 5 may be different orders; dropping duplicate customer IDs destroys legitimate sales.

**Worked example 3 — Categorical cleaning.** " CLOUD ", "cloud" and "Cloud" can map to Cloud. "Unknown Department" requires investigation rather than automatic assignment.



```python
import pandas as pd
records = pd.DataFrame({"id":[1,2,2,2],"projects":[1,3,3,4]})
print(records.duplicated().sum())  # 1
print(records[records.duplicated("id", keep=False)])
```



**Common mistake:** Do not drop records solely because a name repeats. Verify what identifies each record and what constitutes a duplicate.

#### Exact duplicates versus conflicting identities

Identical rows and repeated identifiers are not the same problem. Identical repeated ingestion events may be removed under a documented policy; conflicting records sharing a key require a decision about which source or time is authoritative. A repeated customer ID may be entirely legitimate in a transaction table.

Do not use drop_duplicates on customer ID to clean an order ledger. Preserve the receipt identifier and distinguish duplicate ingestion from genuine repeat purchases.

## Lab 23 learning notes — Standardizing data and types

<!-- unit:lab-23 -->

#### Standardise categories using an explicit mapping

Standardisation makes equivalent records use the same representation. It is not permission to guess what an unknown category means. Use documented aliases and preserve a reason when a value cannot be recognised.

##### Define canonical names

An equipment register uses Laptop and Desktop as official labels.

##### Normalise the text

Remove surrounding whitespace and use a consistent case for matching.

##### Map approved aliases

The alias notebook means Laptop in this fictional register. Unknown labels remain unclassified.

##### Keep evidence

Retain the raw label alongside the normalised label so another person can audit the mapping.

**Worked example**

```python
aliases = {"laptop": "Laptop", "notebook": "Laptop", "desktop": "Desktop"}
raw = [" Laptop ", "NOTEBOOK", "desktop", "unknown"]
for label in raw:
    print(label, "->", aliases.get(label.strip().lower()))
```

**Output**

```text
 Laptop  -> Laptop
NOTEBOOK -> Laptop
desktop -> Desktop
unknown -> None
```

**Apply your understanding:** Design an alias mapping for three transport categories. Show the expected results for whitespace, mixed case and an unrecognised label.

### Types, dates and valid ranges

<!-- lesson:v4-04-types-dates-and-valid-ranges -->

##### 4.3 Types, dates and valid ranges



```python
values = pd.Series(["25","30","unknown","15"])
numeric = pd.to_numeric(values, errors="coerce")
dates = pd.Series(["2027-01-15","invalid","2027-03-01"])
parsed = pd.to_datetime(dates, format="%Y-%m-%d", errors="coerce")
attendance = pd.Series([80,95,105,-5,70])
clean_attendance = attendance.where(attendance.between(0,100))
```



Invalid text becomes missing; invalid dates become NaT. A 105% attendance value violates the defined rule. An unusually high legitimate response time or purchase amount may be an outlier worth investigating, not automatically deleting. Negative quantities can represent returns in retail data; consult the source documentation.

###### Validity: convert, check and record failures

Type conversion answers whether a value can be represented in the target type. Range validation answers whether a converted value satisfies the meaning of the field. A value may pass one check and fail the other.

**Worked example 1 — Projects.** "3" converts to 3; "unknown" cannot convert. A value of −3 converts successfully but is invalid for completed projects.

**Worked example 2 — Dates.** 2027-02-28 is valid; 2027-02-30 is not. Parsing with errors="coerce" marks the impossible date missing.

**Worked example 3 — Attendance.** 105 is numeric but violates the 0–100 rule. A response time of 105 ms may be perfectly valid; rules depend on the variable.



```python
import pandas as pd
raw = pd.Series(["5", "unknown", "-2", "3.5"])
num = pd.to_numeric(raw, errors="coerce")
valid = num.notna() & num.ge(0) & num.mod(1).eq(0)
print(num.where(valid).astype("Int64"))
```



###### Separate type conversion and range validation — static default state

Test a project count. Conversion alone is insufficient.

Inputs: Raw text: 3.5


| Check | Result |
| --- | --- |
| Numeric conversion | 3.5 |
| Non-negative safe integer | Fail |


Missing
Cleaned result; retain a reason for rejection

**Common mistake:** Do not clamp attendance 105 to 100 or replace an unknown project count with zero. Those operations invent measurements.

#### Normalize units and categories without losing evidence

Two numbers can have the same dtype but different units. Convert units to one declared representation before comparison, and preserve original values when the source matters. Use an explicit category mapping; unknown labels should remain flagged rather than be forced into a known category.

Convert kilograms to grams using a documented factor. A negative mass, unknown unit or unrecognized category needs a specific failure reason.

```python
mass = [(1.2,'kg'), (400,'g')]
print([v*1000 if u=='kg' else v for v,u in mass])
```

**Output**

```text
[1200.0, 400]
```

## Lab 24 learning notes — Merging and joining tables

<!-- unit:lab-24 -->

### Keys and cardinality

<!-- lesson:v4-05-keys-and-cardinality -->

#### Module 05 — Multiple tables and joins

##### 5.1 Keys and cardinality

Relational tables separate entities, reducing unnecessary repetition. A primary key uniquely identifies a record; a foreign key references a key in another table. Cardinality describes relationships: one-to-one (person/profile), one-to-many (customer/orders), many-to-one (orders/customer), many-to-many (students/courses). A bridge table resolves many-to-many relationships, often using a composite primary key.

###### Relational cardinality — static default state

Choose a relationship to see its meaning.

Inputs: Relationship: One-to-one (options: One-to-one, One-to-many, Many-to-many)
One person → at most one profile.

###### Keys: identity and relationships

A primary key must identify one row at its table grain. A foreign key connects to a related key. In a many-to-many relationship, a bridge table records each relationship separately.

**Worked example 1 — Retail.** Customer ID uniquely identifies a customer. Many order rows may reference that customer.

**Worked example 2 — Hospital.** Visit ID identifies a visit; patient ID can repeat across several visits.

**Worked example 3 — BIH.** A participant may join multiple projects, and a project may contain multiple participants. The pair (participant_id, project_id) identifies a membership.

**Common mistake:** A name is not necessarily unique. Do not join on names when stable IDs are available.

### Merging

<!-- lesson:v4-05-merging -->

##### 5.2 Merging



```python
import pandas as pd
A = pd.DataFrame({"id":[1,2,3],"name":["Ayanda","Sam","Nandi"]})
B = pd.DataFrame({"id":[2,3,4],"score":[78,91,84]})
print(pd.merge(A,B,on="id",how="inner"))  # IDs 2,3
print(pd.merge(A,B,on="id",how="left"))   # IDs 1,2,3
print(pd.merge(A,B,on="id",how="right"))  # IDs 2,3,4
print(pd.merge(A,B,on="id",how="outer"))  # all four IDs
```



###### Join simulator — static default state

Inspect what each join retains.

Inputs: Join: inner (options: inner, left, right, outer)


| ID | Name | Score |
| --- | --- | --- |
| 2 | Sam | 78 |
| 3 | Nandi | 91 |


2
Joined rows

Inner keeps matches; left retains all left keys; right retains all right keys; outer retains keys from both sides. Unmatched columns are missing. A school may use a left join to retain learners without submissions. Use an outer join to investigate mismatches in two systems.



```python
joined = pd.merge(A,B,on="id",how="outer",validate="one_to_one",indicator=True)
print(joined["_merge"].value_counts())
```



Check missing keys before joining: Pandas may match null keys to one another, unlike typical SQL equality joins. If two rows on the left match three rows on the right, the joined key generates six rows. A review score of 90 repeated across three memberships is not three independent reviews. Use one row per project for project-level statistics.

###### Duplicate-key multiplication — static default state

Each left row matches each right row for the same key.

Inputs: Left matches: 2 (range 1–5); Right matches: 3 (range 1–5)

L1 × R1  L1 × R2  L1 × R3  L2 × R1  L2 × R2  L2 × R3

6
Joined rows

###### Join choices: predict the result before executing

For each key, ask whether matching rows exist on both sides and which unmatched rows must be retained. A join can change both the number of columns and rows. Validate the relationship before using joined values in totals.

**Worked example 1 — School.** Students IDs 1,2,3; submissions IDs 2,3. A left join retains 1 with missing submission; inner returns 2,3 only.

**Worked example 2 — Retail.** Orders reference product IDs. A left join keeps every order while missing product details flag unrecognised IDs.

**Worked example 3 — Reconciliation.** Systems contain IDs 1,2 and 2,3. An outer join returns 1,2,3 and indicates left-only, both and right-only respectively.

**Worked example 4 — Row multiplication.** One review score joined to three membership rows appears three times. Summing those repeated scores is not a valid project-level total.



```python
import pandas as pd
students = pd.DataFrame({"id":[1,2,3]})
submissions = pd.DataFrame({"id":[2,3],"mark":[70,85]})
print(students.merge(submissions,on="id",how="left",validate="one_to_one",indicator=True))
```



**Common mistake:** A join with an unexpected many-to-many relationship can silently inflate counts. Use validate and inspect unmatched keys and totals.

###### Important difference: Pandas and SQL missing join keys

SQL equality does not match NULL to NULL; pandas merge matches missing keys to missing keys. This can unintentionally combine unrelated records. Choose a missing-key policy before joining, and check cardinality using validate. Preserve unmatched left records when a left join is required.


```python
import pandas as pd
left = pd.DataFrame({"id": [1, None], "name": ["Ayanda","Unknown"]})
right = pd.DataFrame({"id": [1, None], "mark": [85, 70]})
print(left.merge(right, on="id", how="left")["mark"].tolist())
# SQL-like left join: remove missing lookup keys first.
matched = left.merge(right.dropna(subset=["id"]), on="id", how="left", validate="many_to_one")
print(matched["mark"].tolist())
```


Expected: [85, 70] in the first merge, [85.0, nan] in the second (numeric types may vary by pandas version). The unknown learner must not automatically inherit the unknown lookup mark. Run both and check the result. In production resolve missing identifiers according to documented policy.

### Concatenation

<!-- lesson:v4-05-concatenation -->

##### 5.3 Concatenation



```python
jan = pd.DataFrame({"product":["Laptop","Mouse"],"quantity":[5,10]})
feb = pd.DataFrame({"product":["Laptop","Mouse"],"quantity":[8,12]})
combined = pd.concat([jan,feb],ignore_index=True)
print(combined.shape)  # (4,2)
```



Concatenation stacks compatible datasets without matching relational keys.

###### Concatenation versus merging

Concatenation appends compatible records; merging aligns related information using keys. Choose according to what the new rows should represent.

**Worked example 1 — Monthly sales.** January and February sales files with the same columns can be concatenated to create a longer sales table.

**Worked example 2 — Product attributes.** A transaction table and a product catalogue should usually be merged by product ID to add product information.

**Worked example 3 — Sensors.** Two days of the same sensor measurements can be concatenated, but duplicate timestamps need investigation.

**Common mistake:** Concatenating tables with different schemas can introduce missing columns; inspect schemas and units first.

[Pandas merging guide](https://pandas.pydata.org/docs/user_guide/merging.html)

#### Validate joins and concatenate safely

A join combines rows using keys, while concatenation usually stacks compatible rows. Before joining, identify the relationship: one-to-one, one-to-many, many-to-one or many-to-many. Duplicate lookup keys may multiply records and inflate sums.

Use a declared cardinality check when the relationship is known, and examine unmatched keys. After concatenation, check field names, types and identity across sources. Do not silently deduplicate legitimate repeated observations.

```python
import pandas as pd
orders = pd.DataFrame({'id':[1,2,3], 'product':[10,10,20]})
lookup = pd.DataFrame({'product':[10,20], 'name':['Pen','Book']})
joined = orders.merge(lookup,on='product',how='left',validate='many_to_one',indicator=True)
print(len(joined))
print(joined['name'].tolist())
```

**Output**

```text
3
['Pen', 'Pen', 'Book']
```

## Lab 25 learning notes — Integrated data-cleaning pipeline

<!-- unit:lab-25 -->

#### Design a repeatable cleaning pipeline

A cleaning pipeline applies several operations in a deliberate order. The important new skill is understanding how one step affects the next and how to verify the final dataset.

##### Preserve the raw records

Make a separate cleaned result and keep the original source unchanged.

##### Choose the order of operations

For a list of email addresses, separate missing values, trim whitespace and normalise according to a documented rule before checking duplicates. Otherwise equivalent values may appear different.

##### Document the policy

In this example only the domain is lowercased; the local part is preserved. Blank values are excluded. Real email validation requires additional rules.

##### Verify and reconcile

Count original, rejected, duplicate and retained records. Run the same pipeline twice on clean output and check that the result is unchanged.

**Worked example**

```python
raw = ["a@EXAMPLE.COM", " a@example.com ", "", None, "b@example.com"]
cleaned = []
for item in raw:
    if item is None or not item.strip():
        continue
    local, domain = item.strip().rsplit("@", 1)  # example inputs are well formed
    value = local + "@" + domain.lower()
    if value not in cleaned:
        cleaned.append(value)
print(cleaned)
```

**Output**

```text
['a@example.com', 'b@example.com']
```

**Apply your understanding:** Design a cleaning pipeline for a different category list. Explain why normalisation must occur before duplicate removal, and how to reconcile record counts.

### Preserve raw data and document decisions

<!-- lesson:v4-04-preserve-raw-data-and-document-decisions -->

##### 4.4 Preserve raw data and document decisions



```python
raw = pd.read_csv("data/raw/participants.csv")
cleaned = raw.copy()
# Apply documented transformations on cleaned.
# Save to data/cleaned/participants.csv after creating its directory.
```



[Pandas missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)

#### Idempotence and audit trails

A cleaning pipeline is idempotent when applying it twice produces the same cleaned result as applying it once. Keep the raw source unchanged, record rule versions and reconcile accepted and rejected rows. A change in cleaning rules should be traceable to a new output version.

Trimming surrounding whitespace is idempotent; blindly adding a prefix is not. Test a second run to discover transformations that accumulate changes.

```python
clean = lambda x: x.strip().lower()
a = '  LAB A  '
print(clean(a) == clean(clean(a)))
```

**Output**

```text
True
```

## Professional teaching and applications

[Read the complete professional teaching and SQL notes for this module](professional-notes.md).
