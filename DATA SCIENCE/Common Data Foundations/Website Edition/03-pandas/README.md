# Module 03 — Data Manipulation — Pandas

> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.

[Course contents](../README.md)

## Lab 14 learning notes — Series and DataFrames

<!-- unit:lab-14 -->

### Series and DataFrames

<!-- lesson:v4-03-series-and-dataframes -->

#### Module 03 — Pandas

##### 3.1 Series and DataFrames

Pandas is a library for inspecting and transforming labelled data. A Series is a one-dimensional labelled collection; a DataFrame is a two-dimensional table with labelled rows and columns. Unlike a typical NumPy numerical array, different DataFrame columns can have different data types.



```python
import pandas as pd
marks = pd.Series([75,80,90], index=["Ayanda","Sam","Nandi"])
print(marks["Sam"])  # 80

df = pd.DataFrame({
    "name": ["Ayanda","Sam","Nandi"],
    "team": ["Data Science","Networking","Cloud"],
    "projects": [2,3,4],
    "attendance": [80,90,95]
})
print(df.shape)  # (3, 4)
```



###### Series and DataFrame: labels, rows and columns

A Series pairs values with index labels; a DataFrame pairs rows and named columns. Selecting one column usually gives a Series. Selecting a list of column names gives a DataFrame.

**Worked example 1 — Weather.** A Series can label temperatures by day: Mon 25, Tue 27, Wed 26. The labels help identify a reading.

**Worked example 2 — Retail.** A DataFrame stores product names, quantities and prices in different columns with suitable types.

**Worked example 3 — Hospital.** A fictional visit table may have one row per visit, so one patient can appear many times. The DataFrame index does not prove patient uniqueness.



```python
import pandas as pd
products = pd.DataFrame({"name":["Mouse","Keyboard"],"price":[150,350]})
print(products.shape)  # (2, 2)
print(type(products["price"]).__name__)  # Series
print(type(products[["price"]]).__name__)  # DataFrame
```



**Common mistake:** df["price"] and df[["price"]] differ: the first selects a Series, the second a one-column DataFrame.

#### Label alignment

A Series has both values and labels. When pandas adds two Series, it normally matches labels rather than positions. This is useful for combining related observations but can produce missing results if labels do not match.

An identifier used as an index should represent the intended observation. Check whether duplicate or missing identifiers are allowed before relying on alignment. A missing aligned result is not automatically zero.

```python
import pandas as pd
a = pd.Series({'A': 4, 'B': 6})
b = pd.Series({'B': 3, 'C': 8})
print((a+b).to_dict())
```

**Output**

```text
{'A': nan, 'B': 9.0, 'C': nan}
```

## Lab 15 learning notes — Importing and exporting datasets

<!-- unit:lab-15 -->

### Loading and inspecting data

<!-- lesson:v4-03-loading-and-inspecting-data -->

##### 3.2 Loading and inspecting data



```python
# Use the method that matches the file format.
# df = pd.read_csv("participants.csv")
# df = pd.read_excel("participants.xlsx")
# df = pd.read_json("participants.json")
print(df.head(3))
print(df.tail())
print(df.columns)
print(df.dtypes)
df.info()
print(df.describe())
print(df.isna().sum())
print(df.duplicated().sum())
print(df.nunique())
```



`head` and `tail` show selected rows; `shape` gives dimensions; `info` describes types and non-null counts; `describe` summarises numerical columns by default. Inspect first rather than immediately cleaning. Download the [UCI Online Retail workbook](https://archive.ics.uci.edu/dataset/352/online-retail), then read a manageable subset with `pd.read_excel("Online Retail.xlsx", nrows=1000)`. Inspect the actual column names, including Quantity, UnitPrice, InvoiceDate and Country. A row represents a transaction line, not necessarily a whole invoice or distinct customer.

###### Inspect before making assumptions

Start with shape, column names, a small sample and data types. Count missing values and check duplicates. Inspect the definition of a row and its units before calculating statistics.

**Worked example 1 — Retail.** A row in the UCI dataset is a transaction line. Counting rows is not the same as counting distinct invoices. Use InvoiceNo.nunique() for distinct non-missing invoice IDs.

**Worked example 2 — Weather.** A daily weather file may use a missing-value code defined in metadata; numeric codes can look like measurements.

**Worked example 3 — BIH.** A participant file with seven rows and six distinct IDs might include a duplicate or conflicting records. Inspect before dropping rows.



```python
import pandas as pd
from io import StringIO
sample = StringIO("id,amount\n1,100\n2,200\n2,300\n3,\n")
df = pd.read_csv(sample)
print(df.shape)  # (4, 2)
print(df["id"].nunique())  # 3
print(df.isna().sum())
```



**Common mistake:** head() only shows the first records; it cannot establish that all records are valid. Check the complete dataset using appropriate summaries.

Browser Studio alternative — use in-memory data

Paste the corresponding complete example into Python Studio; it uses synthetic data rather than a downloaded file. Run code or use Preview plot where available. Local-file examples below are retained for real filesystem practice.



```python
import io
import pandas as pd
csv_text = "id,name,projects_completed\n101,Ayanda,3\n102,Sipho,5\n103,Lerato,2"
json_text = '[{"id":101,"name":"Ayanda","projects_completed":3},{"id":102,"name":"Sipho","projects_completed":5},{"id":103,"name":"Lerato","projects_completed":2}]'
xml_text = '<participants><participant><id>101</id><name>Ayanda</name><projects_completed>3</projects_completed></participant><participant><id>102</id><name>Sipho</name><projects_completed>5</projects_completed></participant><participant><id>103</id><name>Lerato</name><projects_completed>2</projects_completed></participant></participants>'
a = pd.read_csv(io.StringIO(csv_text))
b = pd.read_json(io.StringIO(json_text), orient="records")
c = pd.read_xml(io.StringIO(xml_text), xpath=".//participant", parser="etree")
print(a.equals(b), a.equals(c), a["projects_completed"].sum())
```


Expected: True True 10. These files describe the same observations, so do not concatenate them.

###### Loading CSV, JSON and XML as Pandas DataFrames

Download [participants.csv](../datasets/participants.csv), [participants.json](../datasets/participants.json) and [participants.xml](../datasets/participants.xml). All three describe the same three fictional participants. Use the appropriate reader, then inspect the result.



```python
import pandas as pd

csv_data = pd.read_csv("participants.csv")
json_data = pd.read_json("participants.json", orient="records")
xml_data = pd.read_xml(
    "participants.xml", xpath=".//participant", parser="etree"
)

print(csv_data.to_string(index=False))
print(csv_data.shape)
print(json_data.equals(csv_data))
print(xml_data.equals(csv_data))
```




```
 id   name       department  projects_completed
101 Ayanda     Data Science                   3
102  Sipho Data Engineering                   5
103 Lerato       Networking                   2
(3, 4)
True
True
```



`read_csv` uses column headers. `read_json(..., orient="records")` loads an array of objects. `read_xml` selects each participant element with the XPath expression; `parser="etree"` uses Python's built-in XML parser for this trusted flat example. Each produces a DataFrame. The equality checks are expected for these particular sample files with matching inferred data types and column order, not for every arbitrary file.

###### Flattening nested records



```python
import json
import pandas as pd

with open("participant.json", encoding="utf-8") as file:
    participant = json.load(file)

projects = pd.json_normalize(
    participant, record_path="projects", meta=["name"],
    meta_prefix="participant_"
)
print(projects.to_string(index=False))
```




```
              name    status participant_name
   Retail Analysis Completed           Ayanda
Weather Prediction    Active           Ayanda
```



Download [participant.json](../datasets/participant.json) for this example. `record_path` selects the nested array; `meta` retains the participant's name, and `meta_prefix` distinguishes it from the project's name. The resulting row now represents a project, not a participant. Inspect `head()`, `shape`, `info()`, missing values and data types before assuming data from different sources match.

#### Import/export integrity

Importing a file involves more than reading its rows. Check the delimiter, encoding, header, schema and column types. An identifier such as 0012 should remain text if its leading zero carries meaning. An empty file and a header-only file are different cases.

After exporting, reload the file and check record counts, field types and key values. CSV does not preserve nested structures or all data types automatically, so use a documented schema or another format where necessary.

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

**Output**

```text
['0012', '0013']
10
```

## Lab 16 learning notes — Exploring and inspecting data

<!-- unit:lab-16 -->

#### Investigate a dataset before analysing it

Loading a file only puts its contents into memory. Inspection asks whether the records are suitable for a question. A preview is useful, but it is not evidence that every row is valid.

##### Define a row

Each row below is an order line, not necessarily a different customer.

##### Profile the dataset

Check the row and column counts, data types, missing cells and repeated identifiers. Count distinct customers separately from order lines.

##### Distinguish observations from conclusions

A missing amount is unknown, not zero. A repeated customer ID may simply mean another order.

##### Record the next action

Ask why the amount is missing before choosing a cleaning rule. Keep the raw records unchanged.

**Worked example**

```python
import pandas as pd
orders = pd.DataFrame({"customer": [1, 1, 2], "amount": [80, None, 40]})
print(orders.shape)
print(orders.isna().sum())
print(orders["customer"].nunique())
```

**Output**

```text
(3, 2)
customer    0
amount      1
dtype: int64
2
```

**Apply your understanding:** Profile a small dataset of room bookings. Identify a missing value, a repeated ID and the meaning of a row without changing any data.

#### Profile before interpreting

A profile describes shape, column types, missing counts, distinct keys and reasonable ranges. These are separate checks: a complete column may contain invalid values and a valid-looking key may be duplicated. Establish the unit of observation before counting.

A file with five rows but only three distinct customer IDs might represent five orders, not five customers. Investigate the grain before deleting duplicates.

```python
import pandas as pd
d = pd.DataFrame({'id':[1,1,2,None]})
print(len(d), d.id.nunique(), d.id.isna().sum())
```

**Output**

```text
4 2 1
```

## Lab 17 learning notes — Selecting, filtering and sorting

<!-- unit:lab-17 -->

### Selection, filtering and sorting

<!-- lesson:v4-03-selection-filtering-and-sorting -->

##### 3.3 Selection, filtering and sorting

`loc` selects by label; `iloc` selects by integer position. The DataFrame index is not automatically a unique database key.



```python
print(df["name"])
print(df[["name","attendance"]])
print(df.loc[0,"name"])
print(df.iloc[0,0])
print(df[df["attendance"] >= 85])
print(df[(df["attendance"] >= 80) & (df["projects"] >= 3)])
print(df.sort_values("attendance", ascending=False))
```



###### Filter a DataFrame — static default state

Synthetic demonstration, not the assessment CSV.

Inputs: Minimum attendance: 75 (range 0–100); Team: All (options: All, Data Science, Networking, Cloud); Order: Original (options: Original, Highest first, Lowest first)


| Name | Team | Projects | Attendance |
| --- | --- | --- | --- |
| Ayanda | Data Science | 2 | 80 |
| Sam | Data Science | 3 | 90 |
| Nandi | Networking | 4 | 95 |


3
Matching rows

For element-wise conditions use `&`, `|` and parentheses. For example, a retailer can select items where Quantity >= 10 and UnitPrice > 0. A cloud engineer could filter logs for slow requests and errors.

###### Select, filter and sort: three different operations

Selection chooses columns or positions. Filtering keeps rows matching a condition. Sorting changes row order, not the number of observations. These operations can be combined.

**Worked example 1 — Education.** Select name and mark, filter mark >= 75, then sort by mark descending.

**Worked example 2 — Retail.** Filter Quantity >= 10 and UnitPrice > 0, then select product and quantity columns.

**Worked example 3 — Monitoring.** Filter response times over 100 ms, then sort descending to inspect the slowest requests first.



```python
import pandas as pd
orders = pd.DataFrame({"product":["A","B","C"],"qty":[3,12,15],"price":[100,50,0]},index=[101,205,310])
print(orders.loc[205,"product"])  # B
print(orders.iloc[1,0])  # B
print(orders.loc[(orders["qty"] >= 10) & (orders["price"] > 0), ["product","qty"]])
```



###### Select by label or position — static default state

The index labels are not row positions.

Inputs: Selector: loc (options: loc, iloc); Requested label or position: 205 (options: 0, 1, 2, 101, 205, 310)


| Position | Index label | Product |
| --- | --- | --- |
| 0 | 101 | A |
| 1 | 205 | B |
| 2 | 310 | C |


B
Selection result

**Common mistake:** loc uses the index label; iloc uses position. With index labels [100,200,300], df.loc[200] and df.iloc[1] identify the same row, not df.iloc[200].

#### Deterministic selection and sorting

Label-based selection and position-based selection solve different problems. A filter should use conditions matching the intended business rule, and each condition in a pandas Boolean mask should be enclosed in parentheses. A sort may have ties, so use a stable secondary identifier when the order matters.

Missing values need a documented policy before a top-N report. Sorting by score alone may not uniquely identify the first three records when several scores are equal. Adding an ID as the second key makes the choice reproducible.

```python
import pandas as pd
df = pd.DataFrame({'id':[4,2,3,1], 'score':[80,90,90,60]})
chosen = df.loc[df['score'] >= 80].sort_values(
    ['score','id'], ascending=[False,True])
print(chosen['id'].tolist())
```

**Output**

```text
[2, 3, 4]
```

## Lab 18 learning notes — Grouping and aggregation

<!-- unit:lab-18 -->

### Derived columns and grouping

<!-- lesson:v4-03-derived-columns-and-grouping -->

##### 3.4 Derived columns and grouping



```python
sales = pd.DataFrame({"product":["Laptop","Mouse","Keyboard"],
                      "quantity":[3,10,5], "price":[8500,150,350]})
sales["revenue"] = sales["quantity"] * sales["price"]
print(sales["revenue"].tolist())  # [25500, 1500, 1750]
```



Grouping divides records into categories and summarises each group. Creating useful variables from existing values is often called feature engineering when preparing models.



```python
teams = pd.DataFrame({"team":["Data Science","Networking","Data Science","Networking"],
                      "projects":[2,1,3,4]})
print(teams.groupby("team")["projects"].sum())  # 5 each
print(teams.groupby("team")["projects"].agg(["count","sum","mean","max"]))
```



###### Group and aggregate — static default state

Select an aggregation.

Inputs: Operation: Sum (options: Sum, Mean, Count, Maximum)


| Team | Values | Result |
| --- | --- | --- |
| Data Science | 2, 3 | 5 |
| Networking | 1, 4 | 5 |



A retail analyst may group sales by country or category. Be careful: cancelled retail invoices need a documented treatment before interpreting sales. `count()` counts non-missing values; `size()` counts rows.



```python
sales.to_csv("processed_sales.csv", index=False)
```



###### Grouping: split, calculate and combine

Groupby first splits rows by a key, then applies a calculation to each group and returns a summary. The choice of sum, mean, count or size depends on the question. Derived columns are calculated row by row from aligned data.

**Worked example 1 — Branches.** North has sales 100 and 200; South has 300. Both totals are 300, but their mean sale values are 150 and 300.

**Worked example 2 — BIH.** Team A has project counts 2 and 4; team B has 3 and missing. Group size is 2 for each, but non-missing count is 2 and 1.

**Worked example 3 — Retail.** Line revenue = quantity × unit price. Group line revenues by country, after documenting cancellations and returns.



```python
import pandas as pd
sales = pd.DataFrame({"branch":["North","North","South"],"amount":[100,200,300]})
print(sales.groupby("branch")["amount"].agg(["sum","mean","size"]))
```



###### Group means versus overall mean — static default state

Change group sizes and means. Compare a simple average of group means with the weighted overall mean.

Inputs: Group A count: 2 (range 1–20); Group A mean: 50 (range 0–100); Group B count: 8 (range 1–20); Group B mean: 100 (range 0–100)


| Group | Count | Mean | Total |
| --- | --- | --- | --- |
| A | 2 | 50 | 100 |
| B | 8 | 100 | 800 |


75
Unweighted mean of group means
90
Actual overall mean

**Common mistake:** Do not average group averages to obtain an overall average unless group sizes are equal or you use correct weights.

[Pandas tutorial](https://youtu.be/EXIgjIBu4EU) · [Getting started](https://pandas.pydata.org/docs/getting_started/index.html) · [GroupBy](https://pandas.pydata.org/docs/user_guide/groupby.html)

#### Weighted group comparisons

An overall mean is the sum of all valid observations divided by their count. Taking a simple mean of group means gives each group equal weight, even when their sizes differ. Choose weighting based on the question and report it.

If one team has 2 observations with mean 90 and another has 8 with mean 50, the overall observation mean is 58, not 70.

```python
print((2*90 + 8*50)/10)
print((90+50)/2)
```

**Output**

```text
58.0
70.0
```

## Lab 19 learning notes — Transforming columns

<!-- unit:lab-19 -->

#### Derive useful columns without changing the raw data

A derived column is calculated from existing columns. Unlike grouping, which summarises many rows, a row-wise transformation normally keeps the original number of rows.

##### Choose the measurement

A parcel's shipping cost is its mass multiplied by a rate per kilogram.

##### Keep the units consistent

Convert grams to kilograms before multiplying. The resulting cost is in rand, not rand per kilogram.

##### Preserve the original

Copy the table, calculate a new column and leave the original measurement available for checking.

##### Check special cases

A zero mass gives zero in this simplified model. A missing mass should remain missing; negative masses require investigation.

**Worked example**

```python
import pandas as pd
raw = pd.DataFrame({"mass_g": [500, 1250], "rate": [20, 24]})
result = raw.copy()
result["cost"] = (result["mass_g"] / 1000 * result["rate"]).round(2)
print(result["cost"].tolist())
```

**Output**

```text
[10.0, 30.0]
```

**Apply your understanding:** Create a column for electricity cost from kilowatt-hours and a tariff. Explain the unit of the new column and how missing inputs should behave.

#### Reshaping data

Wide data stores repeated measurements in separate columns; long data puts the measurement name and value in rows. Long format is often easier to group and plot. Melting changes the layout but should not lose the original measurements.

Pivoting returns a wide representation when each combination of index and column labels is unique. When several rows share the same combination, use a documented aggregation with pivot_table or resolve the underlying grain first.

```python
import pandas as pd
wide = pd.DataFrame({'team':['A','B'], 'Jan':[2,4], 'Feb':[3,5]})
long = wide.melt(id_vars='team', var_name='month', value_name='tasks')
print(len(long))
print(long['tasks'].sum())
```

**Output**

```text
4
14
```
