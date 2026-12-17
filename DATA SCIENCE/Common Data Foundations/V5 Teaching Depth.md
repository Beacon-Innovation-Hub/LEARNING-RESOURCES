# CDF V5 — Teaching depth additions (historical standalone reference)

> Read the [Website Edition](Website%20Edition/README.md) for the integrated version of these explanations in their respective lessons.

Teaching-only snapshot of the website repository's 64 additions. Review status does not confer approval or change official assessment rules. Source: [teaching_depth.json](https://github.com/learnxul-lang/BIH-competence-tracker/blob/e771c868f0c99a74dd4e38955f8041032a69f611/project/learning/curriculum_v5/teaching_depth.json).

## Measurement scales and numerical meaning

Lesson ID: `v4-00-quantitative-and-qualitative-data`

A number is not always a quantity. A student number identifies a person, while a mark measures performance. Nominal categories have no natural order. Ordinal categories have an order but the distance between categories is not necessarily equal. Interval measurements have meaningful differences but no meaningful absolute zero, as with Celsius temperature. Ratio measurements, such as mass, have meaningful differences and a true zero.

**Application:** A temperature of 20°C is 10°C warmer than 10°C, but it is not twice as hot on that scale. A mass of 20 kg is twice 10 kg. Choosing the correct scale prevents meaningless calculations.

## Grain, provenance and metadata

Lesson ID: `v4-00-structure-sources-and-observations`

The grain describes exactly what one record represents. One row in a receipt-line table is one purchased item, not one customer or receipt. A variable is one characteristic recorded about that observation. Metadata describes the source, collection date, units, meaning and expected format of the variables.

**Application:** If three receipts contain ten product lines, there are ten line observations and three receipt observations. Counting rows answers a different question from counting unique receipt IDs. Before analysing a source, record its grain and whether it came from direct measurement, an existing system or a secondary report.

## Specific errors and reusable validation

Lesson ID: `lab-07`

A function should separate conversion errors from business-rule failures. An input such as 'abc' cannot be converted to an integer; '-4' can be converted but may fail a rule requiring a non-negative quantity. Handle the expected exception close to the conversion rather than wrapping unrelated code in a broad exception handler.

**Application:** Return an error reason with a failed value so that a caller can decide what to do. Avoid using zero as an error marker when zero is a genuine value. In the example, each result contains either a valid value or a specific failure.

```python
def parse_quantity(text):
    try:
        value = int(text)
    except (ValueError, TypeError):
        return None, 'invalid integer'
    if value < 0:
        return None, 'negative quantity'
    return value, None

print(parse_quantity('0'))
print(parse_quantity('-4'))
print(parse_quantity('abc'))
```

**Expected worked-example output:**

```text
(0, None)
(None, 'negative quantity')
(None, 'invalid integer')
```

## Broadcasting across trailing dimensions

Lesson ID: `lab-11`

NumPy compares array shapes from the last dimension toward the first. Two dimensions are compatible if they are equal or if one of them is 1. A missing leading dimension behaves like 1. This allows one vector to be applied to several rows without writing a Python loop.

**Application:** A two-row, three-column matrix can accept a vector of length three to adjust each column. A vector of length two does not match the trailing dimension. To adjust each row separately, reshape a length-two vector into a two-row, one-column array.

```python
import numpy as np
a = np.array([[10, 20, 30], [40, 50, 60]])
print((a + np.array([1, 2, 3])).tolist())
print((a + np.array([[1], [2]])).tolist())
```

**Expected worked-example output:**

```text
[[11, 22, 33], [41, 52, 63]]
[[11, 21, 31], [42, 52, 62]]
```

## Population and sample variability

Lesson ID: `lab-12`

Population standard deviation describes the spread of a complete population using a divisor of n for variance. Sample variance uses n−1 when estimating the population variance under standard sampling assumptions. A sample standard deviation is undefined for fewer than two observations.

**Application:** Two machines may have the same mean but different spread. Compare the standard deviation together with the reference value to distinguish repeatability from accuracy. If readings are missing, state the policy and the number of usable observations.

```python
import numpy as np
x = np.array([2, 4, 6, 8])
print(round(float(x.std(ddof=0)), 3))
print(round(float(x.std(ddof=1)), 3))
```

**Expected worked-example output:**

```text
2.236
2.582
```

## Label alignment

Lesson ID: `lab-14`

A Series has both values and labels. When pandas adds two Series, it normally matches labels rather than positions. This is useful for combining related observations but can produce missing results if labels do not match.

**Application:** An identifier used as an index should represent the intended observation. Check whether duplicate or missing identifiers are allowed before relying on alignment. A missing aligned result is not automatically zero.

```python
import pandas as pd
a = pd.Series({'A': 4, 'B': 6})
b = pd.Series({'B': 3, 'C': 8})
print((a+b).to_dict())
```

**Expected worked-example output:**

```text
{'A': nan, 'B': 9.0, 'C': nan}
```

## Import/export integrity

Lesson ID: `lab-15`

Importing a file involves more than reading its rows. Check the delimiter, encoding, header, schema and column types. An identifier such as 0012 should remain text if its leading zero carries meaning. An empty file and a header-only file are different cases.

**Application:** After exporting, reload the file and check record counts, field types and key values. CSV does not preserve nested structures or all data types automatically, so use a documented schema or another format where necessary.

```python
import pandas as pd
from io import StringIO
raw = 'id,quantity\n0012,4\n0013,6\n'
df = pd.read_csv(StringIO(raw), dtype={'id': 'string'})
export = df.to_csv(index=False)
restored = pd.read_csv(StringIO(export), dtype={'id': 'string'})
print(restored['id'].tolist())
print(restored['quantity'].sum())
```

**Expected worked-example output:**

```text
['0012', '0013']
10
```

## Deterministic selection and sorting

Lesson ID: `lab-17`

Label-based selection and position-based selection solve different problems. A filter should use conditions matching the intended business rule, and each condition in a pandas Boolean mask should be enclosed in parentheses. A sort may have ties, so use a stable secondary identifier when the order matters.

**Application:** Missing values need a documented policy before a top-N report. Sorting by score alone may not uniquely identify the first three records when several scores are equal. Adding an ID as the second key makes the choice reproducible.

```python
import pandas as pd
df = pd.DataFrame({'id':[4,2,3,1], 'score':[80,90,90,60]})
chosen = df.loc[df['score'] >= 80].sort_values(
    ['score','id'], ascending=[False,True])
print(chosen['id'].tolist())
```

**Expected worked-example output:**

```text
[2, 3, 4]
```

## Reshaping data

Lesson ID: `lab-19`

Wide data stores repeated measurements in separate columns; long data puts the measurement name and value in rows. Long format is often easier to group and plot. Melting changes the layout but should not lose the original measurements.

**Application:** Pivoting returns a wide representation when each combination of index and column labels is unique. When several rows share the same combination, use a documented aggregation with pivot_table or resolve the underlying grain first.

```python
import pandas as pd
wide = pd.DataFrame({'team':['A','B'], 'Jan':[2,4], 'Feb':[3,5]})
long = wide.melt(id_vars='team', var_name='month', value_name='tasks')
print(len(long))
print(long['tasks'].sum())
```

**Expected worked-example output:**

```text
4
14
```

## Missingness and sensitivity

Lesson ID: `lab-21`

Missing values can arise because a measurement was never collected, a sensor failed, or a participant did not respond. The cause matters because the observed records may differ systematically from the missing ones. Removing all incomplete records can change the population represented by an analysis.

**Application:** Compare plausible treatments rather than automatically filling every missing value. Record how many values were originally missing, how many were used and what the treatment did to the result. Replacing missing values with the observed mean can reduce apparent variation and does not recover the actual observations.

```python
import pandas as pd
x = pd.Series([4, None, 8, 12])
print(x.count(), x.mean())
print(x.fillna(0).mean())
print(x.fillna(x.mean()).mean())
```

**Expected worked-example output:**

```text
3 8.0
6.0
8.0
```

## Validate joins and concatenate safely

Lesson ID: `lab-24`

A join combines rows using keys, while concatenation usually stacks compatible rows. Before joining, identify the relationship: one-to-one, one-to-many, many-to-one or many-to-many. Duplicate lookup keys may multiply records and inflate sums.

**Application:** Use a declared cardinality check when the relationship is known, and examine unmatched keys. After concatenation, check field names, types and identity across sources. Do not silently deduplicate legitimate repeated observations.

```python
import pandas as pd
orders = pd.DataFrame({'id':[1,2,3], 'product':[10,10,20]})
lookup = pd.DataFrame({'product':[10,20], 'name':['Pen','Book']})
joined = orders.merge(lookup,on='product',how='left',validate='many_to_one',indicator=True)
print(len(joined))
print(joined['name'].tolist())
```

**Expected worked-example output:**

```text
3
['Pen', 'Pen', 'Book']
```

## Histogram density with unequal bins

Lesson ID: `lab-27`

A histogram groups numerical observations into intervals. With equal bin widths, bar heights can represent counts directly. For unequal bin widths, use density so that the area of a bar, rather than its height alone, represents the proportion of observations in the interval.

**Application:** For a bin with count c, width w and total valid count N, the density is c/(Nw). A wide bin may have more observations than a narrow bin but the same density. Use explicit boundaries and reconcile the sum of bin counts against the valid data.

```python
import numpy as np
x = [0, 1, 2, 3, 4, 5]
counts, edges = np.histogram(x, bins=[0,2,6])
density = counts / (counts.sum()*np.diff(edges))
print(counts.tolist())
print(np.round(density,3).tolist())
```

**Expected worked-example output:**

```text
[2, 4]
[0.167, 0.167]
```

## Multivariate investigation and confounding

Lesson ID: `lab-29`

Univariate analysis studies one variable; bivariate analysis studies two; multivariate analysis investigates more than two together. An overall relationship can change when data is separated into relevant groups. This is why exploratory analysis should examine sample sizes, distributions and plausible explanations.

**Application:** An increase in average performance may reflect a change in the mix of experienced and new participants rather than improvement within either group. Compare group-level findings and the overall summary. Do not claim causation from an observational pattern.

## Tests that discover defects

Lesson ID: `lab-32`

A test describes expected behaviour and compares it with actual behaviour. Choose ordinary, boundary, empty and invalid inputs based on the contract. A good test can fail for a plausible wrong implementation; it does not only confirm a worked example.

**Application:** A regression test preserves the intended behaviour after a defect has been repaired. Test the interface instead of matching the exact implementation so that another correct algorithm can pass.

```python
def valid_age(age):
    return 18 <= age <= 65

assert not valid_age(17)
assert valid_age(18)
assert valid_age(65)
assert not valid_age(66)
print('Four boundary tests passed')
```

**Expected worked-example output:**

```text
Four boundary tests passed
```

## Reproducible execution

Lesson ID: `lab-33`

A reproducible analysis identifies its raw data, software dependencies, configuration and execution steps. Functions should receive explicit inputs and return results without unexpectedly modifying caller data. Use a documented seed when a teaching example relies on random numbers.

**Application:** Record dependency versions in an environment or requirements file, and provide a command that another learner can run. Compare outputs from repeated executions and preserve source data. A seed alone does not guarantee identical results across all software versions.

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

**Expected worked-example output:**

```text
[3, 6, 8]
```

## Convert only after checking the input

Lesson ID: `lab-01`

Text arriving from a form or file may look like a number without being a valid quantity. A conversion changes representation, not meaning. Check the expected syntax and then the allowed range. The text 'False' is nonempty, so bool('False') is True; explicit token mapping is necessary.

**Application:** Store product identifiers as text and quantities as numbers. Reject invalid Boolean tokens instead of silently treating them as false.

```python
print(bool('False'))
print({'true': True, 'false': False}['false'])
```

**Expected worked-example output:**

```text
True
False
```

## Exact monetary arithmetic

Lesson ID: `lab-02`

Binary floating-point numbers cannot represent every decimal fraction exactly. For financial totals, use integer cents or Decimal values created from strings. State the rounding point and method: rounding individual lines and rounding the final sum can give different results.

**Application:** A 12.5% discount on 199 cents is 24.875 cents. Round explicitly according to the business rule; do not assume an integer conversion rounds to the nearest cent.

```python
from decimal import Decimal, ROUND_HALF_UP
x = Decimal('199') * Decimal('0.125')
print(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))
```

**Expected worked-example output:**

```text
25
```

## Decision boundaries and independent failures

Lesson ID: `lab-03`

A threshold needs a defined inclusive or exclusive boundary. An if/elif chain stops at its first true condition; separate if statements can identify several failures. Order matters when rules overlap.

**Application:** A participant can fail both attendance and submission requirements. Record both reasons if remediation needs them, rather than reporting only the first failure.

```python
reasons = []
if 70 < 75: reasons.append('attendance')
if 1 < 2: reasons.append('submissions')
print(reasons)
```

**Expected worked-example output:**

```text
['attendance', 'submissions']
```

## Loop invariants and reconciliation

Lesson ID: `lab-04`

A loop invariant is a property that stays true after each iteration. For a running total, it should equal the sum of the accepted values processed so far. Track rejected records separately so a skipped row cannot disappear without explanation.

**Application:** A transaction report must reconcile processed rows with accepted and rejected rows. Test the empty input as well as a final row that changes the result.

```python
accepted = [5, 7]
rejected = ['?']
print(len(accepted) + len(rejected), sum(accepted))
```

**Expected worked-example output:**

```text
3 12
```

## Order, membership and multiplicity

Lesson ID: `lab-05`

A list keeps order and repeated values; a set supports membership and distinct values. A tuple is useful for a fixed group of fields and can be used as a dictionary key when its members are hashable. Converting to a set loses multiplicity and does not promise the original ordering.

**Application:** When reconciling two enrolment lists, distinct identities answer a different question from attendance events. Preserve the original lists and report both if necessary.

```python
a = ['B','A','B']
print(list(dict.fromkeys(a)))
print(len(a), len(set(a)))
```

**Expected worked-example output:**

```text
['B', 'A']
3 2
```

## Nested updates and accidental shared state

Lesson ID: `lab-06`

A dictionary can contain mutable lists and other dictionaries. Assigning a second variable to the same object does not copy it. A shallow copy creates a new outer dictionary but still shares the nested values. A deep copy recursively copies the nested objects.

**Application:** A reporting routine should not alter its source records. Create a separate result or make an appropriate copy before updating a nested list.

```python
from copy import deepcopy
raw = {'scores': [60, 70]}
report = deepcopy(raw)
report['scores'].append(80)
print(raw['scores'], report['scores'])
```

**Expected worked-example output:**

```text
[60, 70] [60, 70, 80]
```

## Separate computation from presentation

Lesson ID: `lab-08`

A function that calculates a result can return structured data; another function can format that data for a person. Separating these responsibilities makes the calculation testable without reading printed text. Inject inputs rather than relying on hidden global values.

**Application:** An eligibility report can return a status and reasons before a user interface chooses how to display them. Test the returned values independently of the wording of the screen.

## Array types and precision

Lesson ID: `lab-09`

NumPy arrays normally have one dtype. Combining integers and floats may promote values to floats; including text may create a text array. Fixed-width integer arithmetic can overflow. Inspect dtype and choose a representation appropriate to the measured range and precision.

**Application:** A sensor matrix needs numeric values, a declared unit and a known axis meaning. A rectangular shape alone does not establish that the values represent comparable measurements.

```python
import numpy as np
x = np.array([1, 2.5])
print(x.dtype, x.shape)
```

**Expected worked-example output:**

```text
float64 (2,)
```

## Combine masks and retain observations

Lesson ID: `lab-10`

A Boolean mask selects observations without changing the original array. In NumPy, combine element-wise conditions with & and | and parentheses, not Python's scalar and/or. Define how NaN values enter each condition; comparisons against NaN ordinarily return false.

**Application:** When selecting valid temperature readings, keep the original row IDs and the mask so excluded observations can be investigated.

```python
import numpy as np
x = np.array([12, np.nan, 25, 40])
m = np.isfinite(x) & (x >= 15) & (x <= 30)
print(m.tolist(), x[m].tolist())
```

**Expected worked-example output:**

```text
[False, False, True, False] [25.0]
```

## Choose the reduction axis

Lesson ID: `lab-13`

For a matrix with rows representing teams and columns representing weeks, axis 0 reduces the team dimension and produces one value per week. Axis 1 reduces weeks and produces one result per team. Always name the axes before aggregating.

**Application:** A comparison between team totals may be misleading if teams completed different numbers of observations. Report the count behind every mean and use the appropriate denominator.

```python
import numpy as np
a = np.array([[1,2,3],[4,5,6]])
print(a.sum(axis=0).tolist())
print(a.sum(axis=1).tolist())
```

**Expected worked-example output:**

```text
[5, 7, 9]
[6, 15]
```

## Profile before interpreting

Lesson ID: `lab-16`

A profile describes shape, column types, missing counts, distinct keys and reasonable ranges. These are separate checks: a complete column may contain invalid values and a valid-looking key may be duplicated. Establish the unit of observation before counting.

**Application:** A file with five rows but only three distinct customer IDs might represent five orders, not five customers. Investigate the grain before deleting duplicates.

```python
import pandas as pd
d = pd.DataFrame({'id':[1,1,2,None]})
print(len(d), d.id.nunique(), d.id.isna().sum())
```

**Expected worked-example output:**

```text
4 2 1
```

## Weighted group comparisons

Lesson ID: `lab-18`

An overall mean is the sum of all valid observations divided by their count. Taking a simple mean of group means gives each group equal weight, even when their sizes differ. Choose weighting based on the question and report it.

**Application:** If one team has 2 observations with mean 90 and another has 8 with mean 50, the overall observation mean is 58, not 70.

```python
print((2*90 + 8*50)/10)
print((90+50)/2)
```

**Expected worked-example output:**

```text
58.0
70.0
```

## Measure quality across different dimensions

Lesson ID: `lab-20`

Completeness measures presence, validity measures compliance with declared rules, uniqueness measures duplicate identity, and consistency measures agreement between related fields. Accuracy needs comparison with an independent trusted source; internal checks alone cannot prove it.

**Application:** A valid date may be inaccurate if it was recorded on the wrong day. Maintain separate flags and document the source used for verification.

## Exact duplicates versus conflicting identities

Lesson ID: `lab-22`

Identical rows and repeated identifiers are not the same problem. Identical repeated ingestion events may be removed under a documented policy; conflicting records sharing a key require a decision about which source or time is authoritative. A repeated customer ID may be entirely legitimate in a transaction table.

**Application:** Do not use drop_duplicates on customer ID to clean an order ledger. Preserve the receipt identifier and distinguish duplicate ingestion from genuine repeat purchases.

## Normalize units and categories without losing evidence

Lesson ID: `lab-23`

Two numbers can have the same dtype but different units. Convert units to one declared representation before comparison, and preserve original values when the source matters. Use an explicit category mapping; unknown labels should remain flagged rather than be forced into a known category.

**Application:** Convert kilograms to grams using a documented factor. A negative mass, unknown unit or unrecognized category needs a specific failure reason.

```python
mass = [(1.2,'kg'), (400,'g')]
print([v*1000 if u=='kg' else v for v,u in mass])
```

**Expected worked-example output:**

```text
[1200.0, 400]
```

## Idempotence and audit trails

Lesson ID: `lab-25`

A cleaning pipeline is idempotent when applying it twice produces the same cleaned result as applying it once. Keep the raw source unchanged, record rule versions and reconcile accepted and rejected rows. A change in cleaning rules should be traceable to a new output version.

**Application:** Trimming surrounding whitespace is idempotent; blindly adding a prefix is not. Test a second run to discover transformations that accumulate changes.

```python
clean = lambda x: x.strip().lower()
a = '  LAB A  '
print(clean(a) == clean(clean(a)))
```

**Expected worked-example output:**

```text
True
```

## Choose the visual according to the question

Lesson ID: `lab-26`

A bar chart compares discrete categories; a line chart implies an ordered, usually temporal relationship. Missing periods are not zero observations. For magnitude comparisons a zero baseline is generally appropriate; any restricted scale should be clearly labelled.

**Application:** Plot monthly sales on a chronological axis, preserving missing months as gaps. State units and population, and avoid interpreting a slope as causal evidence.

## Paired observations and correlation limits

Lesson ID: `lab-28`

Correlation needs meaningful pairs of observations. Removing missing values from two columns independently can destroy those pairs. Pearson correlation measures linear association, is sensitive to extreme observations, and is undefined when either variable has zero variance.

**Application:** Plot a scatter diagram before summarizing with a coefficient. A nonlinear relationship can have near-zero Pearson correlation; association alone does not establish causation.

```python
import numpy as np
x = [-2,-1,0,1,2]
y = [4,1,0,1,4]
print(round(np.corrcoef(x,y)[0,1], 3))
```

**Expected worked-example output:**

```text
0.0
```

## Communicate uncertainty and denominators

Lesson ID: `lab-30`

A percentage requires a stated numerator, denominator and population. A change from 20% to 25% is 5 percentage points and a 25% relative increase. Estimates from small or selective samples need appropriate limitations.

**Application:** A clear finding states the comparison, actual observed counts, relevant period and uncertainty. It separates evidence from a recommendation or possible explanation.

```python
before, after = .20, .25
print(round(100*(after-before), 1), round(100*(after-before)/before, 1))
```

**Expected worked-example output:**

```text
5.0 25.0
```

## Design a validation contract

Lesson ID: `lab-31`

A schema defines required fields and types; business rules define allowable values and relationships. Validation should distinguish structural failures from rule violations. A useful result returns reasons and record identifiers, not merely a single success flag.

**Application:** An invoice can have valid numeric quantities and still fail a total reconciliation rule. Write both checks and define whether the row is rejected or sent for review.

## Evidence that another analyst can reproduce

Lesson ID: `lab-34`

A technical report should identify the input source and date, assumptions, transformation rules, software versions, execution command, expected outputs and limitations. Evidence includes reproducible artifacts rather than only screenshots. Record decisions that affected the population or denominator.

**Application:** Ask a reviewer to rerun the analysis on a clean environment and explain any differences. Avoid including credentials or identifiable records in a public repository.

## From question to defensible evidence

Lesson ID: `v4-00-data-and-information`

Data describes recorded observations. Information arises when those observations are interpreted in context, such as a total with its unit and population. A metric is not a fact about everyone unless the data covers that population. A decision requires both evidence and the conditions under which it is reliable.

**Application:** Twenty returned books out of one hundred loans is a return proportion for that collection period. It does not establish a return proportion for every library.

## Interpreter and environment

Lesson ID: `v4-01-setup-and-first-program`

The interpreter runs Python source; the environment contains installed packages and versions. An editor is not itself the runtime. The same code can behave differently if dependencies, file paths or inputs change.

**Application:** Record Python and package versions and use a small reproducible command before troubleshooting a longer program.

```python
import sys
print(sys.version_info.major)
```

**Expected worked-example output:**

```text
3
```

## Database design and analytical grain

Lesson ID: `df001`

A normalized operational database protects individual facts from inconsistent updates; an analytical warehouse often arranges facts and dimensions to answer reporting questions efficiently. Both need a declared grain, keys and integrity checks.

**Application:** An order header and its line items have different grains. Summing an order total after joining to its items repeats the header value. Reconcile totals at the original grain before reporting.

## Governance as accountable decisions

Lesson ID: `df002`

Governance assigns ownership, stewardship and decision rights. A data owner approves intended use; a steward maintains definitions and quality; a custodian operates storage and controls. A catalogue describes what exists; lineage records how data moves and changes.

**Application:** For a disputed attendance metric, identify the owner, definition, source, transformation and approval history. A dashboard is not a substitute for a governed metric definition.

## Privacy by design and risk

Lesson ID: `df003`

Data minimization collects only fields required for a legitimate purpose. Pseudonymized data can still be personal information when re-identification is possible. Access control, encryption, retention and audit logging protect different parts of the lifecycle; none alone establishes compliance.

**Application:** Use fictional records for teaching. For a real system, document purpose, authorization, retention and access reviews under the organization's approved POPIA processes; escalate uncertain decisions to the responsible information officer.

## Quality measurement and remediation

Lesson ID: `df004`

Quality metrics require declared denominators and testable rules. A high completeness rate does not prove accuracy, and an apparently improving score can result from excluding difficult rows. Retain exception counts and review the effect of a rule change.

**Application:** If 90 of 100 records pass a rule and ten failures are excluded, reporting 100% without the exclusion count conceals the original issue. Compare quality before and after remediation.

## Inference, effect size and assumptions

Lesson ID: `df005`

A confidence interval quantifies uncertainty under a sampling model; a p-value measures compatibility with the null model, not the probability that the null is true. Effect size addresses practical magnitude. Independent sampling, distributional assumptions and model fit must be checked before interpreting either.

**Application:** A tiny statistically detectable change may not justify a business intervention. Report the estimated difference, interval, sampling assumptions and a threshold of practical importance; inspect residuals for regression.

## Reliable incremental pipelines

Lesson ID: `df006`

A pipeline separates extraction, validation, transformation and loading. A watermark tracks which source events have been processed, but late records and retries must be considered. Idempotent writes and stable event identities prevent accidental duplicate insertion.

**Application:** Store a rejected-record audit trail and checkpoint only after a successful committed load. Test a retry and an out-of-order event before trusting an incremental pipeline.

## Metric contracts and dashboard verification

Lesson ID: `df007`

A dashboard metric must specify population, time window, dimensions, units and calculation. A filter changes the applicable denominator as well as the numerator. Ratios often need recomputation from totals rather than averaging displayed ratios.

**Application:** A departmental pass rate should use the count of passed participants divided by the count eligible for that report. A no-data group is different from a zero-percent group. Reconcile the underlying table to each visual.

## Cloud reliability, costs and isolation

Lesson ID: `df008`

Cloud storage, compute and managed databases have different failure and billing characteristics. Availability describes access to a service, durability describes preservation of data, and backups enable recovery. Regions, permissions, encryption and lifecycle policies require explicit decisions.

**Application:** Compare the cost and recovery requirements for storing a reproducible analytics export versus a transactional database. A replicated deletion may still remove all live replicas; backups need a tested restore process.

## Evidence-led data storytelling

Lesson ID: `df009`

An analytical story starts with a question and a decision context, then presents the evidence, its uncertainty and its limits. Forecasts and historical observations must be labelled separately. Select comparisons that reflect the actual population rather than visually dramatic but unrepresentative examples.

**Application:** A report can show that completion increased during a programme without claiming the programme caused it. Explain alternative influences and what further evidence would support a causal conclusion.

## Transfer competence and independent evidence

Lesson ID: `df010`

Recognition of a familiar term is different from choosing a suitable method in an unfamiliar situation. Review questions should test conceptual understanding, scenario interpretation and practical application separately. A defensible answer identifies the issue, proposes a method and explains the trade-off.

**Application:** After completing a practice question, explain why a plausible alternative would fail. Use a fresh dataset and a documented validation approach for performance practice; self-review scores are not certification results.

## Choose storage by access pattern

Lesson ID: `sql-01`

A relational database organizes data into related tables and supports queries and integrity constraints. Files can be useful for interchange, but concurrent updates and cross-table constraints need stronger coordination. A database engine is distinct from SQL, the language used to interact with it.

**Application:** Identify whether the workload is transactional, analytical or a temporary exchange before choosing the storage system.

## Relationships and referential integrity

Lesson ID: `sql-02`

A primary key identifies a row; a foreign key refers to an existing parent key. A nullable foreign key may represent an optional relationship. A many-to-many relationship uses a junction table with an appropriate uniqueness constraint.

**Application:** An enrolment table links students to courses. A unique student-course pair prevents duplicate enrolments if that is the declared rule; it does not prevent a student from attending several courses.

## Functional dependencies and normalization

Lesson ID: `sql-03`

A functional dependency means one set of attributes determines another. First normal form removes repeating groups; second removes partial dependencies on a composite key; third removes inappropriate transitive dependencies. Normalization depends on the business rules, not just the number of columns.

**Application:** If department code determines department name, storing both on every participant record risks inconsistent names after an update. Separate departments and reference their key.

## Constraints, schema changes and transactions

Lesson ID: `sql-04`

NOT NULL, UNIQUE, CHECK and FOREIGN KEY constraints prevent different integrity failures. A schema change must consider existing data, defaults and compatibility. Transactions group related changes so a failure can roll back the whole logical operation.

**Application:** Before changing a nullable column into a required field, inspect existing NULL values and define a migration plan; do not invent replacements without evidence.

## SQL three-valued predicates

Lesson ID: `sql-05`

SQL predicates may evaluate to true, false or unknown. A WHERE clause keeps only true rows, so comparison with NULL does not select missing values; use IS NULL or IS NOT NULL.

**Application:** A price filter price > 100 excludes rows with missing prices. Report missing prices separately instead of interpreting exclusion as a price of zero.

## Deterministic ordering and logical precedence

Lesson ID: `sql-06`

AND normally binds more tightly than OR, but parentheses make the intended expression clear. Without ORDER BY SQL does not guarantee row order. Add a stable tie-breaker when using LIMIT or pagination.

**Application:** ORDER BY score DESC, student_id ASC makes a top-ten selection reproducible when scores tie. Decide whether the task requires exactly ten rows or includes all tied scores.

## Aggregates and denominators

Lesson ID: `sql-07`

COUNT(*) counts rows; COUNT(column) counts non-NULL values. SUM and AVG generally ignore NULL, and SUM over no applicable values may return NULL. WHERE filters rows before grouping; HAVING filters groups after aggregation.

**Application:** A report of mean sensor temperature needs both the average and the number of nonmissing readings. Keep groups with no measurements visible when the business question requires them.

## Join multiplicity and unmatched keys

Lesson ID: `sql-08`

An inner join keeps matching pairs; a left join also preserves unmatched left rows. A condition on the right table placed in WHERE can accidentally remove those unmatched rows. Duplicate join keys multiply result pairs.

**Application:** Count rows and unique source keys before and after joining. For optional active lookup rows, put the active condition in the ON clause if unmatched left rows must survive.

## Set operations versus row multiplicity

Lesson ID: `sql-09`

UNION removes duplicate result rows while UNION ALL preserves them. INTERSECT finds common distinct rows and EXCEPT finds distinct rows present only in the first result. Column count, ordering and compatible values matter.

**Application:** Combine daily order events with UNION ALL when each event should be retained; use a stable event identifier and a separate deduplication rule if ingestion duplicates are possible.

## Correlated subqueries and missing values

Lesson ID: `sql-10`

A correlated subquery refers to values from the outer query. EXISTS tests whether a matching row exists and avoids multiplying outer rows. NOT IN can evaluate to unknown if its list contains NULL; NOT EXISTS is often safer for an anti-join.

**Application:** Find departments without active participants using NOT EXISTS with the matching department key. Test an empty participant table and a participant whose department is missing.

## Explicit text, date and number semantics

Lesson ID: `sql-11`

Functions can standardize presentation without establishing that source data is correct. TRIM removes surrounding spaces, but canonical category mapping is a separate business rule. SQLite dates are commonly stored as ISO text or numeric timestamps; document timezone and units.

**Application:** A malformed date should be flagged before calculating elapsed days. Use explicit formats and do not silently convert an invalid value into a valid-looking default.

## Reusable query stages

Lesson ID: `sql-12`

A CTE is scoped to a statement and helps name intermediate transformations. A view stores a query definition, not necessarily a materialized result. Temporary tables are session-scoped and may hold intermediate data for repeated operations.

**Application:** Separate raw filtering, aggregation and final selection into named stages. Inspect intermediate counts to locate an incorrect denominator.

## Indexes and evidence of performance

Lesson ID: `sql-13`

Indexes can speed selective lookup, sorting or joins, but add storage and write-maintenance cost. Composite-index column order matters for matching query patterns. A planner may choose a scan even when an index exists.

**Application:** Use EXPLAIN QUERY PLAN and repeated, comparable timings on realistic data. Verify that the indexed and unindexed queries return the same rows; a faster wrong answer is not an improvement.

## Debug query stages and preserve data

Lesson ID: `sql-14`

Distinguish syntax errors, schema errors and logically incorrect results. Test a small SELECT and expand clauses gradually; compare intermediate counts and expected rows. Use transactions and a practice database for destructive changes.

**Application:** If a join yields twice the expected total, inspect duplicate join keys before applying DISTINCT. DISTINCT may hide a real multiplicity error.

## Bound parameters and type-aware transfer

Lesson ID: `sql-15`

Pass values through database-driver parameters rather than interpolating strings into SQL. Parameters represent values, not table or column names. Check inferred pandas dtypes and missing-value representation after reading a query result.

**Application:** When importing customer IDs, preserve their identity representation. Test a name containing an apostrophe, an empty result and a NULL numeric column.

## Historical dimensions and integrated reconciliation

Lesson ID: `sql-16`

A fact table records events at a declared grain. A slowly changing dimension can preserve versions with non-overlapping effective date ranges. Historical facts must join to the dimension version valid at event time rather than the latest version.

**Application:** A customer who moves cities should not cause an earlier sale to change its original city in a historical report. Reconcile fact counts and monetary totals before and after the dimensional join.
