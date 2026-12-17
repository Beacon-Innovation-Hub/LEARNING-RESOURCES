# Module 06 — Reliable Data Practices

> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.

[Course contents](../README.md)

## Lab 31 learning notes — Data validation

<!-- unit:lab-31 -->

#### Translate a business rule into a validation contract

A validation contract specifies what input is permitted and how invalid input is recognised. It lets different parts of a system agree on the meaning of valid data.

##### Specify the rule

A booking duration must be an integer from 1 to 120 minutes. Booleans are not durations.

##### Check type before range

A string such as '30' is not an integer until it is converted under a separate input policy.

##### Check boundaries

Both 1 and 120 are valid; 0 and 121 are not. True is rejected even though Python treats bool as a subclass of int.

##### Choose the response

Return a Boolean when the caller only needs acceptance or rejection. A larger system may need a detailed reason.

**Worked example**

```python
def valid_duration(value):
    return type(value) is int and 1 <= value <= 120

for value in [1, 120, 0, True, "30"]:
    print(valid_duration(value))
```

**Output**

```text
True
True
False
False
False
```

**Apply your understanding:** Write the contract for valid parcel quantities and identify normal, boundary and invalid-type examples.

### Validation and documentation

<!-- lesson:v4-08-validation-and-documentation -->

#### Module 08 — Validation and documentation

Validation checks whether inputs and results satisfy expectations. Correct syntax is not enough: `sum([80,90,70])/4` runs but gives 60 instead of 80. A syntax error violates grammar; a runtime error occurs during execution (e.g. dividing by zero); a logical error produces the wrong result despite executing.

#### Design a validation contract

A schema defines required fields and types; business rules define allowable values and relationships. Validation should distinguish structural failures from rule violations. A useful result returns reasons and record identifiers, not merely a single success flag.

An invoice can have valid numeric quantities and still fail a total reconciliation rule. Write both checks and define whether the row is rejected or sent for review.

## Lab 32 learning notes — Automated testing

<!-- unit:lab-32 -->

### Rules and testing

<!-- lesson:v4-08-rules-and-testing -->

##### 8.1 Rules and testing



| Validation | Example |
| --- | --- |
| Schema | Required columns exist |
| Type | ID is integer |
| Range | Attendance 0–100 |
| Uniqueness | IDs not repeated |
| Completeness | Required fields present |
| Referential integrity | Foreign keys match |
| Reconciliation | Totals agree independently |
| Reproducibility | Rerun from original data |



###### Validate a participant record — static default state

IDs 1, 2 and 3 already exist.

Inputs: ID: 4; Attendance: 85; Projects: 2


| Rule | Result |
| --- | --- |
| Unique positive integer ID | Pass |
| Attendance 0–100 | Pass |
| Non-negative integer count | Pass |


Valid
Overall result



```python
def calculate_average(values):
    if not values:
        return None
    return sum(values) / len(values)

assert calculate_average([10,20,30]) == 20
assert calculate_average([5]) == 5
assert calculate_average([]) is None
```



###### Test a defective average function — static default state

Compare division by 3 versus division by actual length.

Inputs: Implementation: Defective (options: Defective, Corrected)


| Input | Expected | Actual | Result |
| --- | --- | --- | --- |
| [10,20,30] | 20 | 20 | Pass |
| [5] | 5 | 1.667 | Fail |
| [10,20,30,40] | 25 | 33.333 | Fail |
| [] | None | None | Pass |
| [0,0] | 0 | 0 | Pass |


3/5
Tests passed

Test normal inputs, boundaries, invalid input, empty collections and unusual but valid values. Assertions are useful in tests; use explicit exceptions for essential production validation because assertions can be disabled.



```python
assert df["participant_id"].notna().all()
assert df["participant_id"].is_unique
assert df["attendance_rate"].dropna().between(0,100).all()
team_counts = df.groupby("team").size()
assert team_counts.sum() == df["team"].notna().sum()
```



###### Testing: normal, boundary, invalid and empty cases

Testing compares actual behaviour against a defined expected result. Select inputs that exercise different branches. A passed example is evidence for that case only, not proof of correctness for every input.

**Worked example 1 — Attendance.** 0 of 20 and 20 of 20 must give 0% and 100%. Test 21 of 20 and zero total as invalid.

**Worked example 2 — Average.** A defective function dividing by 3 passes a three-element case but fails a one-element case.

**Worked example 3 — Identifiers.** [1,2] passes; [1,1] fails uniqueness; [True,2] fails the strict integer rule even though bool is a subclass of int in Python.



```python
def average(values):
    return sum(values) / len(values) if values else None

assert average([10,20,30]) == 20
assert average([5]) == 5
assert average([]) is None
assert average([0,0]) == 0
```



###### Test a classifier at and around its boundary — static default state

Compare inclusive and exclusive pass thresholds.

Inputs: Mark: 50 (range 0–100); Comparison: >= (options: >=, >)


| Case | Expected | Actual | Test |
| --- | --- | --- | --- |
| 50 | Pass | Pass | Passed |



**Common mistake:** Do not choose test cases only because you know they will pass. Test the boundaries and the ways your code could fail.

#### Tests that discover defects

A test describes expected behaviour and compares it with actual behaviour. Choose ordinary, boundary, empty and invalid inputs based on the contract. A good test can fail for a plausible wrong implementation; it does not only confirm a worked example.

A regression test preserves the intended behaviour after a defect has been repaired. Test the interface instead of matching the exact implementation so that another correct algorithm can pass.

```python
def valid_age(age):
    return 18 <= age <= 65

assert not valid_age(17)
assert valid_age(18)
assert valid_age(65)
assert not valid_age(66)
print('Four boundary tests passed')
```

**Output**

```text
Four boundary tests passed
```

## Lab 33 learning notes — Modular and reproducible code

<!-- unit:lab-33 -->

### Reproducibility

<!-- lesson:v4-08-reproducibility -->

##### 8.2 Reproducibility

Reproducibility means another person can repeat the analysis with the same data, code, assumptions and compatible environment.



```bash
python --version
python -m pip freeze > requirements.txt
# On a compatible environment:
python -m pip install -r requirements.txt
```




```python
import numpy as np
rng = np.random.default_rng(42)
scores = rng.integers(50,101,size=10)
```



Record Python/library versions, OS, random seeds and source metadata. A data dictionary describes fields, meanings and validation rules.



| Field | Type | Rule |
| --- | --- | --- |
| participant_id | integer | positive, unique |
| name | string | non-empty fictional name |
| team | category | recognised value or documented missingness |
| experience_level | ordinal | defined categories |
| join_date | date | valid or documented missing |
| github_username | string | may be missing |
| projects_completed | nullable integer | non-negative |
| attendance_rate | nullable float | 0–100 |



###### Reconcile, document and reproduce

Independent validation compares results from two different calculation paths. Documentation records assumptions and inputs so another person can rerun the process. Repeatability requires a compatible environment, not just a screenshot.

**Worked example 1 — Retail.** Compare total sales from the original line table with the sum of grouped country totals. Account for missing categories and returns.

**Worked example 2 — BIH.** Compare number of cleaned rows to raw rows minus documented removed duplicates. Confirm that joining memberships does not change the number of distinct participants unexpectedly.

**Worked example 3 — Research.** Record the dataset URL, version or download date, units, transformations and dependency versions. Seed random simulations when repeatability is needed.

**Common mistake:** Do not overwrite raw data or report a total without the filtering rules used to produce it.

#### Reproducible execution

A reproducible analysis identifies its raw data, software dependencies, configuration and execution steps. Functions should receive explicit inputs and return results without unexpectedly modifying caller data. Use a documented seed when a teaching example relies on random numbers.

Record dependency versions in an environment or requirements file, and provide a command that another learner can run. Compare outputs from repeated executions and preserve source data. A seed alone does not guarantee identical results across all software versions.

```python
def adjusted(values, offset):
    return [x+offset for x in values]

original = [1, 4, 6]
first = adjusted(original, 2)
second = adjusted(original, 2)
assert original == [1, 4, 6]
assert first == second
print(first)
```

**Output**

```text
[3, 6, 8]
```

## Lab 34 learning notes — Technical documentation

<!-- unit:lab-34 -->

#### Write documentation another developer can actually use

Documentation explains how to use a function, what its inputs and outputs mean, and what happens in unusual cases. It is different from a comment that describes one line of code.

##### State purpose and units

A function that converts minutes to hours should say which unit it receives and returns.

##### Define inputs

Specify accepted types and assumptions. The example accepts non-negative numbers and does not perform validation.

##### Describe the result

The output is a floating-point number. It is not rounded unless the contract says so.

##### Include an example

Show a small input and expected result. Keep the documentation consistent when the implementation changes.

**Worked example**

```python
def to_hours(minutes):
    """Convert a non-negative duration in minutes to hours.

    Assumes a numeric input. Returns a float without rounding.
    Example: to_hours(90) returns 1.5.
    """
    return minutes / 60

print(to_hours(90))
```

**Output**

```text
1.5
```

**Apply your understanding:** Document a function that converts kilometres to metres, including input assumptions, output type, units and a worked example.

#### Evidence that another analyst can reproduce

A technical report should identify the input source and date, assumptions, transformation rules, software versions, execution command, expected outputs and limitations. Evidence includes reproducible artifacts rather than only screenshots. Record decisions that affected the population or denominator.

Ask a reviewer to rerun the analysis on a clean environment and explain any differences. Avoid including credentials or identifiable records in a public repository.

## Professional teaching and applications

[Read the complete professional teaching and SQL notes for this module](professional-notes.md).
