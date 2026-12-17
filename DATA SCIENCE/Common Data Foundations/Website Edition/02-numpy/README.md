# Module 02 — Numerical Computing — NumPy

> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.

[Course contents](../README.md)

## Lab 09 learning notes — Creating NumPy arrays

<!-- unit:lab-09 -->

### Arrays and vectorisation

<!-- lesson:v4-02-arrays-and-vectorisation -->

#### Module 02 — NumPy

##### 2.1 Arrays and vectorisation

NumPy is a library for numerical computing using multidimensional arrays. A NumPy array has a common data type. Vectorisation performs operations on entire arrays without explicit Python loops over individual elements. This is useful in scientific computing, sensor processing and engineering.



```python
import numpy as np
print([10,20,30] * 2)            # list repeats
print(np.array([10,20,30]) * 2)  # [20 40 60]
temperatures = np.array([20,25,30,35])
print(temperatures + 273.15)     # Kelvin
```



###### Lists versus arrays — static default state

A list repeats; NumPy multiplies elements.

Inputs: Multiplier: 2 (range 1–5)
List:
10  20  30  10  20  30
Array:
20  40  60



```python
voltage = np.array([12,24,48])
current = np.array([2,3,4])
print(voltage * current)  # [24 72 192] watts
velocity = np.array([1,2,3,4])
print(0.5 * 2 * velocity**2)  # [1. 4. 9. 16.] joules
```



###### Vectorised calculations: element-by-element reasoning

An array operation usually pairs corresponding values rather than treating rows as a single number. NumPy often avoids explicit Python iteration, but shapes and units still matter.

**Worked example 1 — Prices.** [100,200,300] × 0.9 gives [90,180,270].

**Worked example 2 — Electrical power.** Voltages [12,24] and currents [2,3] give powers [24,72] W. Each voltage pairs with its own current.

**Worked example 3 — Calibration.** Sensor readings [21.0,22.5,23.2] plus a correction of −0.2 give [20.8,22.3,23.0].



```python
import numpy as np
price = np.array([100, 200, 300])
print(price * .9)
print(np.array([12,24]) * np.array([2,3]))
```



**Common mistake:** Do not multiply arrays of unrelated observations merely because their lengths match. Confirm that their positions describe the same entities.

Browser Studio alternative — use in-memory data

Paste the corresponding complete example into Python Studio; it uses synthetic data rather than a downloaded file. Run code or use Preview plot where available. Local-file examples below are retained for real filesystem practice.



```python
import io
import numpy as np
source = io.StringIO("id,name,department,projects_completed\n101,Ayanda,Data Science,3\n102,Sipho,Data Engineering,5\n103,Lerato,Networking,2")
projects = np.loadtxt(source, delimiter=",", skiprows=1, usecols=3, dtype=int)
print(projects, projects.sum(), round(projects.mean(), 2))
```


Expected: [3 5 2] 10 3.33.

###### Reading numerical columns from CSV with NumPy

NumPy specialises in numerical arrays. Download [participants.csv](../datasets/participants.csv) and select only the fourth column (zero-based index 3), skipping the header.



```python
import numpy as np

projects = np.loadtxt(
    "participants.csv", delimiter=",", skiprows=1,
    usecols=3, dtype=int
)

print(projects)
print(projects.sum())
print(round(projects.mean(), 2))
```




```
[3 5 2]
10
3.33
```



`delimiter` specifies the field separator, `skiprows=1` skips the header, `usecols=3` selects the project count, and `dtype=int` requests integers. NumPy computes the total and mean across the array. For this clean, simple sample the method works; a general mixed-type or quoted CSV is better read with Pandas or Python's CSV module. Use `genfromtxt` with explicit missing-value handling where appropriate; NumPy is not a general JSON/XML parser.

### Dimensions and properties

<!-- lesson:v4-02-dimensions-and-properties -->

##### 2.2 Dimensions and properties

A 1-D array has one axis. A 2-D array has rows and columns. A colour image can have three axes: height, width, channels.



```python
a = np.array([[10,20,30],[40,50,60]])
print(a.ndim, a.shape, a.size)  # 2 (2, 3) 6
print(a.dtype)  # actual type depends on array/platform
np.zeros(4)
np.ones(4)
np.arange(0,10,2)  # [0 2 4 6 8]
np.linspace(0,10,5)  # [0., 2.5, 5., 7.5, 10.]
np.zeros((100,200,3))  # example image shape
```



###### Array shapes and creation methods

Shape tells you the length of each axis. A 2 by 3 matrix has two rows, three columns and six elements. reshape reorganises elements without changing their count.

**Worked example 1 — Education.** Four learners and three subject scores form shape (4,3), with size 12.

**Worked example 2 — Images.** A colour image of height 100, width 200 and three channels has shape (100,200,3).

**Worked example 3 — Simulation.** np.arange(0,10,2) generates 0,2,4,6,8; np.linspace(0,10,5) generates five equally spaced values including 10 by default.



```python
import numpy as np
a = np.arange(12).reshape(3, 4)
print(a.shape, a.ndim, a.size)  # (3, 4) 2 12
print(np.linspace(0, 100, 5))
```



###### Array shape and element count — static default state

Reshape 12 elements into rows and columns.

Inputs: Rows: 3 (range 1–6); Columns: 4 (range 1–12)


| Col 0 | Col 1 | Col 2 | Col 3 |
| --- | --- | --- | --- |
| 0 | 1 | 2 | 3 |
| 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 |



**Common mistake:** reshape(3,3) cannot reshape six values because nine slots are required. Check size before reshaping.

#### Array types and precision

NumPy arrays normally have one dtype. Combining integers and floats may promote values to floats; including text may create a text array. Fixed-width integer arithmetic can overflow. Inspect dtype and choose a representation appropriate to the measured range and precision.

A sensor matrix needs numeric values, a declared unit and a known axis meaning. A rectangular shape alone does not establish that the values represent comparable measurements.

```python
import numpy as np
x = np.array([1, 2.5])
print(x.dtype, x.shape)
```

**Output**

```text
float64 (2,)
```

## Lab 10 learning notes — Indexing, slicing and filtering

<!-- unit:lab-10 -->

### Indexing, slicing and filtering

<!-- lesson:v4-02-indexing-slicing-and-filtering -->

##### 2.3 Indexing, slicing and filtering



```python
scores = np.array([[75,80,90],[65,70,85],[90,95,88]])
print(scores[1,2])   # 85
print(scores[0,:])   # [75 80 90]
print(scores[:,1])   # [80 70 95]
```



###### Array indexing — static default state

Choose an element, row or column.

Inputs: Selection: Element (options: Element, Row, Column); Row index: 1 (range 0–2); Column index: 2 (range 0–2)

75  80  90

65  70  85

90  95  88

85
Selected values

A Boolean mask selects elements satisfying a condition.



```python
scores = np.array([55,75,82,91,60])
print(scores >= 75)  # [False True True True False]
print(scores[scores >= 75])  # [75 82 91]
diameters = np.array([9.98,10.02,10.10,9.89,10.01])
accepted = diameters[(diameters >= 9.95) & (diameters <= 10.05)]
print(accepted)  # [9.98 10.02 10.01]
```



###### Manufacturing quality control — static default state

Filter components around 10 mm.

Inputs: Tolerance (mm): 0.05 (range 0.01–0.15)


| Diameter | Status |
| --- | --- |
| 9.98 | Accepted |
| 10.02 | Accepted |
| 10.10 | Rejected |
| 9.89 | Rejected |
| 10.01 | Accepted |


3
Accepted components

###### Indexing and Boolean masks: trace the selection

Use row and column indices to select values. A Boolean mask is a sequence of True and False values of the appropriate shape. Applying it keeps values at True positions.

**Worked example 1 — Marks.** For [[70,80],[60,90]], a[1,0] is 60 and a[:,1] is [80,90].

**Worked example 2 — Quality control.** [9.98,10.02,10.10] with tolerance ±0.05 around 10 keeps 9.98 and 10.02.

**Worked example 3 — Server telemetry.** [20,150,35,220] >= 100 produces [False, True, False, True], then filtering returns [150,220].



```python
import numpy as np
latency = np.array([20, 150, 35, 220])
mask = latency >= 100
print(mask)
print(latency[mask])  # [150 220]
```



###### Trace a Boolean mask — static default state

Apply a threshold to four latency readings.

Inputs: Minimum latency (ms): 100 (range 0–250)


| Value | Mask | Selected |
| --- | --- | --- |
| 20 | False | — |
| 150 | True | 150 |
| 35 | False | — |
| 220 | True | 220 |


150  220

**Common mistake:** Use parentheses around each comparison and & for element-wise AND. Python and cannot combine whole NumPy Boolean arrays in this manner.

#### Combine masks and retain observations

A Boolean mask selects observations without changing the original array. In NumPy, combine element-wise conditions with & and | and parentheses, not Python's scalar and/or. Define how NaN values enter each condition; comparisons against NaN ordinarily return false.

When selecting valid temperature readings, keep the original row IDs and the mask so excluded observations can be investigated.

```python
import numpy as np
x = np.array([12, np.nan, 25, 40])
m = np.isfinite(x) & (x >= 15) & (x <= 30)
print(m.tolist(), x[m].tolist())
```

**Output**

```text
[False, False, True, False] [25.0]
```

## Lab 11 learning notes — Array operations and broadcasting

<!-- unit:lab-11 -->

### Broadcasting

<!-- lesson:v4-02-broadcasting -->

##### 2.4 Broadcasting

Broadcasting combines arrays of compatible shapes. From the trailing dimension, sizes must be equal or one of them must be 1 (missing leading dimensions behave as 1).



```python
marks = np.array([[70,80,90],[60,75,85]])
bonus = np.array([2,3,1])
print(marks + bonus)  # [[72 83 91], [62 78 86]]
```



The vector is applied to each row, just as a calibration correction could be applied to each set of sensor readings.

###### Broadcasting — static default state

Choose a bonus shape to test compatibility.

Inputs: Bonus shape: (3,) (options: (3,), (1,), (2,1), (2,)); Bonus A: 2 (range 0–10); Bonus B: 3 (range 0–10); Bonus C: 1 (range 0–10)

A: (2,3) · B: (3,)


| Subject 1 | Subject 2 | Subject 3 |
| --- | --- | --- |
| 70 | 80 | 90 |
| 60 | 75 | 85 |


[2,3,1]
B 

| Subject 1 | Subject 2 | Subject 3 |
| --- | --- | --- |
| 72 | 83 | 91 |
| 62 | 78 | 86 |


(2,3)
Result shape

###### Broadcasting: compatible and incompatible shapes

NumPy compares shapes from the last axis backwards. Equal dimensions or a dimension of size 1 are compatible. A scalar works with any numerical array. Broadcasting does not require physically copying every value.

**Worked example 1 — Scalar.** Add 5 to [10,20] to obtain [15,25].

**Worked example 2 — Columns.** A (2,3) matrix plus a (3,) vector adds one value to each column in both rows.

**Worked example 3 — Rows.** A (2,3) matrix plus a (2,1) array adds one value to all columns in each respective row.



```python
import numpy as np
a = np.array([[10,20,30],[40,50,60]])
print(a + np.array([1,2,3]))
print(a + np.array([[100],[200]]))
```



**Common mistake:** Adding a (2,3) matrix to a (2,) array fails because the last dimensions 3 and 2 are incompatible. Reshape the second array to (2,1) if row-wise addition is intended.

#### Broadcasting across trailing dimensions

NumPy compares array shapes from the last dimension toward the first. Two dimensions are compatible if they are equal or if one of them is 1. A missing leading dimension behaves like 1. This allows one vector to be applied to several rows without writing a Python loop.

A two-row, three-column matrix can accept a vector of length three to adjust each column. A vector of length two does not match the trailing dimension. To adjust each row separately, reshape a length-two vector into a two-row, one-column array.

```python
import numpy as np
a = np.array([[10, 20, 30], [40, 50, 60]])
print((a + np.array([1, 2, 3])).tolist())
print((a + np.array([[1], [2]])).tolist())
```

**Output**

```text
[[11, 22, 33], [41, 52, 63]]
[[11, 21, 31], [42, 52, 62]]
```

## Lab 12 learning notes — Numerical statistics

<!-- unit:lab-12 -->

### Aggregation and statistics

<!-- lesson:v4-02-aggregation-and-statistics -->

##### 2.5 Aggregation and statistics

Aggregation summarises values. `np.sum`, `np.mean`, `np.median`, `np.min`, `np.max`, `np.std`, `np.var`, `np.argmax` and `np.argmin` are common operations. `argmax` returns an index, not the maximum value.



```python
a = np.array([[10,20,30],[40,50,60]])
print(a.mean(axis=0))  # [25. 35. 45.] one per column
print(a.mean(axis=1))  # [20. 50.] one per row
```



###### Aggregation axes — static default state

Axis 0 gives column summaries, axis 1 gives row summaries.

Inputs: Axis: 0 (options: 0, 1); Operation: Mean (options: Mean, Sum)


| Column 0 | Column 1 | Column 2 |
| --- | --- | --- |
| 10 | 20 | 30 |
| 40 | 50 | 60 |


[25,35,45]
Aggregation result

Machine A produces [98,99,100,101,102]; machine B produces [80,90,100,110,120]. Both have mean 100, but their population standard deviations are about 1.41 and 14.14 respectively. Machine B has much greater variation. Standard deviation describes how spread out values are around the mean. NumPy defaults to population standard deviation; `ddof=1` gives the conventional sample standard deviation.

###### Same mean, different spread — static default state

Compare machines with different measurement variability.

Inputs: Spacing of machine B: 10 (range 1–20)
Machine A
98  99  100  101  102
Machine B
80  90  100  110  120


| Machine | Mean | Population SD |
| --- | --- | --- |
| A | 100 | 1.414 |
| B | 100 | 14.142 |



###### Aggregation: choose the axis and statistic

An aggregation reduces several values into a summary. axis=0 reduces the first dimension and gives a result per column of a 2-D matrix. axis=1 reduces the second dimension and gives a result per row.

**Worked example 1 — Classroom.** Rows are students and columns are subjects. Row means describe each student; column means describe each subject.

**Worked example 2 — Retail.** Rows are branches and columns are days. Sum by row to obtain branch totals; sum by column to obtain daily totals.

**Worked example 3 — Manufacturing.** Both [99,100,101] and [90,100,110] average 100. Their population standard deviations differ, which helps assess consistency.



```python
import numpy as np
a = np.array([[2,4],[6,8]])
print(a.sum(axis=0))  # [8 12]
print(a.sum(axis=1))  # [6 14]
print(a.mean())  # 5.0
```



**Common mistake:** argmax returns a position. np.argmax([10,50,20]) is 1; np.max returns 50. The global maximum may not identify all tied maxima.

[NumPy beginner guide](https://numpy.org/doc/stable/user/absolute_beginners.html) · [Tutorial](https://youtu.be/zI5ducyfyNc) · [API reference](https://numpy.org/doc/stable/reference/)

#### Population and sample variability

Population standard deviation describes the spread of a complete population using a divisor of n for variance. Sample variance uses n−1 when estimating the population variance under standard sampling assumptions. A sample standard deviation is undefined for fewer than two observations.

Two machines may have the same mean but different spread. Compare the standard deviation together with the reference value to distinguish repeatability from accuracy. If readings are missing, state the policy and the number of usable observations.

```python
import numpy as np
x = np.array([2, 4, 6, 8])
print(round(float(x.std(ddof=0)), 3))
print(round(float(x.std(ddof=1)), 3))
```

**Output**

```text
2.236
2.582
```

## Lab 13 learning notes — Project performance analysis

<!-- unit:lab-13 -->

#### Compare project performance across several measurements

A matrix can represent teams in rows and weeks in columns. The new skill is choosing the correct axis and explaining the meaning of each summary, rather than repeating how arrays are created.

##### Identify the unit of observation

In this example a row represents one team and a column represents one week. All values measure the same quantity: tasks completed.

##### Choose a calculation for the question

A team total uses axis=1. A weekly total uses axis=0. A total across every team and week uses no axis.

##### Interpret the shape

Two teams and three weeks produce two team totals and three weekly totals. Check the shape before trusting a result.

##### Recognise limitations

A team with more people may complete more tasks without being more efficient. Missing observations must not be treated as zero unless that is what they mean.

**Worked example**

```python
import numpy as np
completed = np.array([[4, 6, 8], [3, 9, 6]])
print(completed.sum(axis=1))
print(completed.sum(axis=0))
```

**Output**

```text
[18 18]
[ 7 15 14]
```

**Apply your understanding:** Construct a different three-team matrix. Compare total and average tasks per team and explain why the correct axis matters.

#### Choose the reduction axis

For a matrix with rows representing teams and columns representing weeks, axis 0 reduces the team dimension and produces one value per week. Axis 1 reduces weeks and produces one result per team. Always name the axes before aggregating.

A comparison between team totals may be misleading if teams completed different numbers of observations. Report the count behind every mean and use the appropriate denominator.

```python
import numpy as np
a = np.array([[1,2,3],[4,5,6]])
print(a.sum(axis=0).tolist())
print(a.sum(axis=1).tolist())
```

**Output**

```text
[5, 7, 9]
[6, 15]
```
