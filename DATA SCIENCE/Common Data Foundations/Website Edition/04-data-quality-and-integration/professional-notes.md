

<!-- professional:df004 -->

## DF004 — Data quality management

## 1. What is data quality?

Data quality describes how suitable and reliable a dataset is for its intended purpose.

Incorrect data can produce incorrect conclusions, even when the analyst uses the correct mathematical techniques.

### Dimensions of data quality

| Dimension | Question |
|---|---|
| Accuracy | Is the information correct? |
| Completeness | Is required information missing? |
| Consistency | Does information agree across sources? |
| Timeliness | Is the information up to date? |
| Validity | Does it follow the required rules? |
| Uniqueness | Are there unnecessary duplicates? |

## 2. Common data quality problems

Consider the following dataset:

| ID | Name | Mark | Department |
|---|---|---:|---|
| 101 | Thando | 85 | Data Science |
| 102 | Musa | — | Data Engineering |
| 103 | Ayanda | 150 | Data Analytics |
| 101 | Thando | 85 | Data Science |
| 104 | Lerato | 65 | data science |

This dataset contains missing values, duplicates, inconsistent naming and an invalid mark.

### Interactive simulation — Data Cleaning Laboratory



**Dataset Inspector — static default state**



Inputs: a: false; b: false; c: false; d: false.

Unaddressed issue types **4**

Initial actions taken **0%**

Records awaiting verification **0**



| ID | Name | Mark | Department |
| --- | --- | --- | --- |
| 101 | Thando | 85 | Data Science |
| 102 | Musa | Missing | Data Eng. |
| 103 | Ayanda | 150 | Data Analytics |
| 101 | Thando | 85 | Data Science |
| 104 | Lerato | 65 | data science |



Select cleaning operations to address the dataset's problems.



## 3. Data cleaning using Pandas

~~~python
import pandas as pd

df = pd.read_csv("students.csv")

## Remove exact duplicate rows
df = df.drop_duplicates()

## Identify missing values
print(df.isnull().sum())

## Standardise department names
df["department"] = (
    df["department"].str.strip().str.title()
)

## Identify invalid marks
invalid = df["mark"].notna() & (
    (df["mark"] < 0) | (df["mark"] > 100)
)

print(df[invalid])
~~~

Students will learn why missing values should not automatically be replaced with zero, and why outliers should be investigated rather than automatically deleted.

Additional content will include data profiling, validation rules, missing-data mechanisms, imputation, sampling bias and quality monitoring.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF004-L01 | Profile a dataset containing quality problems |
| DF004-L02 | Clean and validate a CSV dataset using Pandas |
| DF004-L03 | Generate a data quality report |

### Additional teaching and visual examples

## DF004 — Data quality management

### Visual 07 — Data profiling report

A data engineer receives 10,000 customer records.



**profiling — static default state**



![Data chart](diagrams/profiling-1.svg)


**Affected records

Chart data



| Category | Affected records |
| --- | --- |
| Missing | 420 |
| Duplicates | 180 |
| Invalid | 230 |
| Inconsistent | 310 |
| Outdated | 140 |



The completeness of the required field being evaluated can be calculated as:



$$
\text{Completeness}=
\frac{10000-420}{10000}\times100
$$





$$
=95.8\%
$$



The exact overall percentage of problematic records cannot be calculated by simply adding every category, because a single record may contain multiple problems.

### Visual 08 — Before and after data cleaning



**before after — static default state**



![Data chart](diagrams/before-after-2.svg)


**Before cleaning  **After cleaning

Chart data



| Category | Before cleaning | After cleaning |
| --- | --- | --- |
| Validity | 74 | 98 |
| Completeness | 82 | 96 |
| Consistency | 68 | 97 |
| Uniqueness | 86 | 100 |



### Visual 09 — Identifying measurement errors



**temperature — static default state**



![Data chart](diagrams/temperature-3.svg)


**Sensor temperature

Chart data



| Category | Sensor temperature |
| --- | --- |
| 08:00 | 22 |
| 09:00 | 23 |
| 10:00 | 25 |
| 11:00 | 26 |
| 12:00 | 95 |
| 13:00 | 28 |
| 14:00 | 27 |
| 15:00 | 26 |



A weather station records temperatures between 22°C and 28°C, but suddenly reports 95°C.

Is this an actual event, a malfunctioning sensor or a recording error?

Learners should investigate the measurement before deciding whether to remove, correct or retain it. This is particularly relevant to scientific experiments, manufacturing and Internet of Things (IoT) systems.

#### Quality measurement and remediation

Quality metrics require declared denominators and testable rules. A high completeness rate does not prove accuracy, and an apparently improving score can result from excluding difficult rows. Retain exception counts and review the effect of a rule change.

If 90 of 100 records pass a rule and ten failures are excluded, reporting 100% without the exclusion count conceals the original issue. Compare quality before and after remediation.
