# Python for Data — Common Foundations (legacy reference)

> **Current course:** [Common Data Foundations (CDF)](Common%20Data%20Foundations/README.md) — Beginner to Intermediate Competency Programme. This historical nine-lab guide is supplementary; the current website's official V3 progression uses 34 laboratories, six phase assessments and a capstone. See the linked course version record for the V5 review status.

**Beacon Innovation Hub · Beginner → Intermediate**

Common prerequisite for Data Analyst, Data Scientist and Data Engineer.

[Main guided course: Python for Data Analytics](https://youtu.be/wUSDVGivd-8) · [Python beginner tutorial](https://youtu.be/b093aqAZiPU)

Work through each module: learn the concept, recreate the example, complete the lab, validate the result and submit evidence. Use fictional data only. Never upload private participant records.

## Course map

```bilm
course-roadmap
```


| Module | Topic | Practical |
|---|---|---|
| 01 | Python fundamentals | Labs 01–02 |
| 02 | NumPy | Lab 03 |
| 03 | Pandas | Lab 04 |
| 04 | Data cleaning | Lab 05 |
| 05 | Multiple tables and joins | Lab 06 |
| 06 | Data visualization | Lab 07 |
| 07 | Exploratory data analysis | Lab 08 |
| 08 | Validation and documentation | Lab 09 |
| 09 | Integrated foundation | Common Data Project |

The foundation is complete only after practical work and technical defence, not by watching videos. Junior classification additionally requires the specialist foundation and the applicable BIH assessment.

## 01 — Python fundamentals

Use Python to represent participant information, calculate values and automate repeated operations.

**Learn**

- [ ] Variables, numbers, strings, booleans and None
- [ ] Lists, tuples, sets and dictionaries
- [ ] Operators, comparisons and conditional statements
- [ ] Loops and list comprehensions
- [ ] Functions, parameters and return values
- [ ] Modules and basic classes
- [ ] Exception handling and input validation

**Example**

```python
participant = {"name": "Ayanda", "team": "Data Science", "projects_completed": 2}
participant["projects_completed"] += 1
print(participant["name"], participant["projects_completed"])
```

[Python documentation](https://docs.python.org/3/) · [Official tutorial](https://docs.python.org/3/tutorial/) · [Data structures](https://docs.python.org/3/tutorial/datastructures.html) · [Control flow and functions](https://docs.python.org/3/tutorial/controlflow.html) · [Classes](https://docs.python.org/3/tutorial/classes.html) · [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)

Optional practice: [CheckiO](https://py.checkio.org/), [CodeCombat](https://codecombat.com/), [CodinGame](https://www.codingame.com/).

### Lab 01 — Participant Registration

Create a list containing fictional participant dictionaries.

```python
participants = [
    {"name": "Ayanda", "team": "Data Science", "projects_completed": 2, "github": True},
    {"name": "Lerato", "team": "Networking", "projects_completed": 1, "github": False},
    {"name": "Sam", "team": "Data Science", "projects_completed": 3, "github": True},
    {"name": "Thabo", "team": "Cloud", "projects_completed": 0, "github": False},
    {"name": "Nandi", "team": "Networking", "projects_completed": 4, "github": True}
]

def count_by_team(records):
    # Return a dictionary mapping each team to its participant count.
    pass
```

- [ ] Display each participant's name and team; check GitHub availability.
- [ ] Add LinkedIn and technical-skills fields and display the skills.
- [ ] Increment a participant's completed projects.
- [ ] Implement count_by_team; calculate the total, most common team(s) and average projects completed.

For the unchanged sample, the counts are Data Science: 2, Networking: 2, Cloud: 1. The average projects completed is 2. Handle an empty input by returning an empty dictionary from count_by_team.

**Submit:** Python code containing count_by_team(records), plus your extended registration solution. Test the unchanged sample before making mutations.

### Lab 02 — Project Evaluation Engine

```bilm
weighted-score
```


| Criterion | Weight |
|---|---:|
| Technical feasibility | 40% |
| Market potential | 30% |
| Impact | 20% |
| Presentation | 10% |

```python
def calculate_project_score(technical, market, impact, presentation):
    # Return a score from 0 to 100, rounded to 2 decimal places.
    pass

def classify_project(score):
    # Return the classification string.
    pass
```

| Score | Classification |
|---|---|
| 80–100 | High Potential |
| 65 to below 80 | Promising |
| 50 to below 65 | Requires Development |
| Below 50 | Major Revision Required |

- [ ] Calculate the weighted score; reject invalid inputs outside 0–100 with ValueError.
- [ ] Evaluate five fictional projects; find the highest score and average.
- [ ] Classify results automatically and test the boundaries.

Example: calculate_project_score(80, 70, 90, 60) returns 77.0; classify_project(77) returns "Promising".

**Submit:** Both functions, sample evaluations and evidence of input validation.

## 02 — NumPy

```bilm
numpy-array
```


NumPy stores numerical data in arrays and supports efficient vectorized calculations.

[NumPy tutorial](https://youtu.be/zI5ducyfyNc) · [Additional tutorial](https://youtu.be/QUT1VHiLmmI) · [Beginner guide](https://numpy.org/doc/stable/user/absolute_beginners.html) · [User guide](https://numpy.org/doc/stable/user/) · [API reference](https://numpy.org/doc/stable/reference/)

**Learn**

- [ ] Arrays, dimensions, shape and data types
- [ ] Indexing, slicing and filtering
- [ ] Vectorized operations and broadcasting
- [ ] Aggregation and statistical operations

```python
import numpy as np

a = np.array([[10, 20], [30, 40]])
print(a.shape)          # (2, 2)
print(a.mean(axis=1))   # [15. 35.]
```

### Lab 03 — Innovation Project Scores

```bilm
project-heatmap
```


```python
import numpy as np

scores = [
    [78, 82, 75, 80],
    [91, 88, 84, 90],
    [65, 71, 69, 74],
    [84, 79, 88, 86],
    [58, 64, 61, 67]
]

def project_means(rows):
    # Convert rows to a NumPy array.
    # Return the mean of each row as a plain Python list.
    pass
```

Columns: technical, market, impact, presentation.

- [ ] Find the array shape and project count.
- [ ] Compute mean per project and criterion, maximum technical score, minimum presentation score and population standard deviation.
- [ ] Find the highest-performing project and projects averaging above 75.
- [ ] Use vectorized operations rather than manual loops.

For [[10,20],[30,40]], project_means returns [15.0,35.0].

**Submit:** project_means(rows), analysis and interpretation. Return lists rather than NumPy array objects from the tested function.

## 03 — Pandas

Pandas makes it easier to inspect and transform structured tables.

[Pandas tutorial](https://youtu.be/EXIgjIBu4EU) · [Additional resource](https://youtu.be/2uvysYbKdjM) · [Getting started](https://pandas.pydata.org/docs/getting_started/index.html) · [User guide](https://pandas.pydata.org/docs/user_guide/index.html) · [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html) · [GroupBy](https://pandas.pydata.org/docs/user_guide/groupby.html)

**Learn**

- [ ] Series, DataFrames, CSV and Excel files
- [ ] head, tail, info and describe
- [ ] Column selection, filtering and sorting
- [ ] Missing values and duplicate records
- [ ] Grouping, aggregation, merging, joining and column transformations

### Lab 04 — Community Participant Inspection

```bilm
participant-table
```


Use this synthetic CSV as a reproducible starting point.

```csv
participant_id,name,team,experience_level,join_date,github_username,projects_completed,attendance_rate
1,Ayanda,Data Science,Beginner,2026-01-05,ayanda,2,80
2,Lerato,Networking,Beginner,2026-02-01,,1,65
3,Sam,data science,Junior,2026-02-10,sam,3,90
4,Thabo,Cloud,Beginner,invalid,thabo,0,105
5,Nandi,Networking,Junior,2026-03-01,nandi,4,95
5,Nandi,Networking,Junior,2026-03-01,nandi,4,95
6,Mika,DataScience,Beginner,2026-03-12,mika,unknown,
```

Save as participants.csv locally, or load its text with io.StringIO and pandas.read_csv in a browser Python session.

```python
def inspect_records(records):
    # Input: list of dictionaries with the same fields.
    # Return {"rows": ..., "missing_team": ..., "duplicate_rows": ...}
    # Count None or empty string as a missing team.
    # Count duplicate rows beyond the first occurrence.
    pass
```

- [ ] Inspect shape, data types, descriptive statistics, missingness and duplicate counts.
- [ ] Examine unique categories, invalid dates, unexpected types and attendance outside 0–100.
- [ ] Expand the sample to at least 30 fictional participants for your extended investigation.

**Submit:** inspect_records(records), inspection report and expanded synthetic dataset. Do not clean the raw records yet.

## 04 — Data cleaning

```bilm
cleaning-workflow
```


Detect → Document → Decide → Transform → Validate.

[Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)

### Lab 05 — Clean the Participant Records

```bilm
cleaning-log
```


Use the Lab 04 CSV. Preserve the raw file and create a separate cleaned version.

```python
def normalize_team(value):
    # For Data Science aliases (including DataScience) return "Data Science".
    # For Networking and Cloud aliases return "Networking" and "Cloud".
    # Strip surrounding whitespace and ignore capitalization.
    # Return None for None, blank or unrecognized values.
    pass
```

- [ ] Detect duplicates and document the chosen removal rule.
- [ ] Normalize team names and report unknown categories.
- [ ] Parse dates and mark invalid dates as missing.
- [ ] Convert projects_completed to numeric; do not assume missing means zero.
- [ ] Mark impossible attendance values as missing; do not silently clamp them.
- [ ] Compare raw and cleaned row counts, keys, types and missingness.

Use a cleaning log:

| Problem | Evidence | Decision | Transformation | Validation |
|---|---|---|---|---|
| Inconsistent team names | data science, DataScience | Standardize known aliases | Normalize text | Check allowed categories |

**Submit:** normalize_team(value), cleaning code, cleaned records and completed log.

## 05 — Multiple tables and joins

```bilm
database-relations
```


Use primary and foreign keys to combine related records. Validate join cardinality before interpreting results.

[Merge, join and concatenate](https://pandas.pydata.org/docs/user_guide/merging.html)

### Lab 06 — Joining Data

Use cleaned participant IDs from Lab 05 with the following small tables. All records are fictional.

```csv
project_id,category,status
101,Education,Active
102,Research,Complete
103,Education,Active
```

```csv
participant_id,project_id
1,101
3,101
5,102
1,103
6,103
```

```csv
project_id,review_score
101,78
102,91
103,84
```

Save the three tables as projects.csv, project_members.csv and reviews.csv.

```python
def project_member_counts(members):
    # Return a dict of project_id -> count of unique participant_ids.
    # Repeated identical membership records must count only once.
    pass
```

- [ ] Identify primary keys, foreign keys and key types.
- [ ] Join participants, memberships, projects and reviews using explicit cardinality.
- [ ] Detect unmatched records and unexpected duplication; compare row counts.
- [ ] Identify the largest teams, most active technical teams, highest review scores and members on multiple projects.
- [ ] Calculate average score by project category and participation by category.

Expected member counts from the supplied memberships: projects 101, 102 and 103 have 2, 1 and 2 members respectively. In the tested function use string project IDs as dictionary keys.

**Submit:** project_member_counts(members), joined table, answers and join validation evidence.

## 06 — Data visualization

```bilm
chart-selection
```


Choose the chart to match the analytical question.

[Visualization resource](https://www.youtube.com/watch?v=OZOOLe2imFo) · [Matplotlib getting started](https://matplotlib.org/stable/users/getting_started/) · [Quick start](https://matplotlib.org/stable/users/explain/quick_start.html) · [Plot types](https://matplotlib.org/stable/plot_types/index.html)

**Learn**

- [ ] Bar, line, scatter and histogram charts
- [ ] Appropriate chart selection, axes, titles, labels and legends
- [ ] Interpretation and misleading chart avoidance

### Lab 07 — Community Insights

Using the cleaned and integrated tables, visualize participants by team, projects by category and status, attendance distribution, review scores, projects completed, mean score by category and attendance versus completion.

```python
import matplotlib.pyplot as plt

def team_chart_data(records):
    # Return counts by team as a dictionary, excluding missing teams.
    pass

# Use your function to construct a labelled bar chart.
```

For each chart, state the observation, pattern, interpretation and suggested next action. Use a line chart only for an ordered time series; if no time series is available, explain why.

**Submit:** team_chart_data(records), plotting code, figures and brief interpretations. If the in-site terminal cannot display figures, attach repository evidence generated in a local notebook. A numeric test does not verify chart quality.

## 07 — Exploratory data analysis

Investigate patterns, anomalies and relationships before drawing conclusions. Correlation is not evidence of causation.

### Lab 08 — Community Performance Investigation

```bilm
eda-scatter
```


Use the cleaned tables or your expanded fictional dataset.

```python
def attendance_summary(values):
    # Ignore None values; return count and mean rounded to 2 decimals.
    # For no valid values return {"count": 0, "mean": None}.
    # Input values are valid numeric percentages or None.
    pass
```

- [ ] Compare participation and attendance by team; investigate growth only if dates support it.
- [ ] Compare project membership, project categories and review scores.
- [ ] Examine attendance versus project completion.
- [ ] Identify possible underrepresentation or projects needing investigation.
- [ ] Record what the sample cannot establish.

Example: attendance_summary([80, None, 90]) returns {"count": 2, "mean": 85.0}.

**Submit:** attendance_summary(values), at least three supported findings and limitations. Avoid causal claims from observational data.

## 08 — Validation and documentation

A successful execution is not sufficient evidence of a correct result.

### Lab 09 — Validate the Analysis

```python
def validate_participant_ids(ids):
    # Return True only if every ID is a positive integer and all IDs are unique.
    # Booleans are not IDs. An empty list is valid.
    pass
```

- [ ] Check row and column counts, types, missingness, unique keys and impossible values.
- [ ] Reconcile join results and aggregations against independently calculated totals.
- [ ] Re-run your transformations from the raw data and verify reproducibility.
- [ ] Record data source, purpose, assumptions, transformations, joins, validation and limitations.

**Submit:** validate_participant_ids(ids), validation report and reproducible instructions.

## 09 — Integrated foundation

### Competence Assessment — BIH Community Data Investigation

```bilm
assessment-rubric
```


**Question:** What does the fictional data reveal about participant engagement, project activity and areas for further investigation?

Work independently on the expanded dataset. Preserve raw files and demonstrate the skills from every module.

- [ ] Describe the datasets, fields, types, keys and relationships.
- [ ] Identify missingness, duplicates, invalid values and inconsistent categories.
- [ ] Document cleaning decisions and validate the transformed data.
- [ ] Join tables safely and validate joins and aggregations.
- [ ] Apply filtering, sorting, grouping and descriptive statistics.
- [ ] Produce appropriate, labelled figures and interpret them.
- [ ] Explain at least five meaningful findings and evidence-based recommendations.
- [ ] Provide reproducible instructions, assumptions and limitations.

Recommended repository structure:

```text
BIH-data-foundations/
  data/raw/
  data/cleaned/
  notebooks/analysis.ipynb
  outputs/figures/
  src/cleaning.py
  README.md
  requirements.txt
```

**Submit:** Repository link, analysis report and validation evidence. Never overwrite the original raw data or use real participant information.

**Technical defence:** Explain how you selected data types, handled missingness and duplicates, validated joins, chose charts and justified conclusions. Demonstrate a small modification to your code.

Assessment follows the tracker rubric: practical implementation /60, technical defence /30, documentation and modification /10. The 65/100 assessment threshold does not automatically grant Junior classification or unlock a level. Browser practice results are advisory; the assessor verifies the work.

## Next step

```bilm
lesson-completion
```


After the common foundation and its competence assessment, proceed to the chosen specialist foundation:

[Data Analyst](Data%20Analyst/) · [Data Scientist](Data%20Scientist/) · [Data Engineer](Data%20Engineer/)

