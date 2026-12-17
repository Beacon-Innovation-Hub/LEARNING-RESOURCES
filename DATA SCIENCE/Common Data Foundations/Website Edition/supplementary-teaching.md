# Supplementary and fallback teaching notes

These are the website's original core teaching explanations and guided examples, displayed when expanded teaching is unavailable or during demonstration. They are not additional mandatory laboratories. Independent exercises, answer reveals and official contracts are excluded.

## Lab 01 — Variables and data types

A variable is a name that refers to a value. Python creates it when you assign a value with =. A name may refer to another value later. A variable name cannot contain spaces or begin with a digit.

A data type tells Python what a value means and what operations are possible. An int is a whole number, a float is a decimal number, a str is text, and a bool is True or False. None means no value is available. A number in quotation marks is text, not a number.

Convert text to a number before doing arithmetic. int('21') gives 21; float('2.5') gives 2.5. Use type(value) to inspect a type. A dictionary can store several named fields; put each key in quotes and separate keys and values with colons.

**Analogy:** Think of labelled containers in a kitchen: one holds flour, another sugar. The label is the variable name; the contents are its value.

### Syntax

- `age = 21`: Store the integer 21 under the name age.
- `int('21')`: Convert numeric text to a whole number.
- `float('2.5')`: Convert text to a decimal number.
- `{'name': 'Ada', 'age': 21}`: A dictionary with two named fields.

### Worked example

```python
age = int('21')
print(age + 1)
```


### Trace

- **Read input:** '21' → str — Quotation marks mean the input is text.
- **Convert:** int('21') → 21 — The string becomes an integer.
- **Store:** age = 21 — The name refers to the integer.
- **Calculate:** 21 + 1 → 22 — Adding one now gives a numeric result.

### Common mistakes

- '21' + 1 — Python cannot add text to an integer. Convert the text first.
- int('hello') — Not all text is a number. Check input or handle ValueError.

**Career application:** Data analysts convert CSV columns into usable numbers; data engineers check field types before loading databases.

### Guided demonstration: From raw text to a usable record

```python
def make_book(pages, price, title):
    page_count = int(pages)
    cost = float(price)
    return {'pages': page_count, 'price': cost, 'title': title}

print(make_book('120', '25.50', 'Science'))
```

**Output**

```text
{'pages': 120, 'price': 25.5, 'title': 'Science'}
```

- Define a small function with three input names. A function is a reusable set of instructions; the names inside parentheses receive the supplied values.
- Convert the two numeric strings separately. The title stays text. Python reports type(3.5).__name__ as 'float'; __name__ gives the type's name.
- Return a dictionary: each quoted key describes the value after its colon. The result is not just printed inside the function; return gives it to the caller.

## Lab 02 — Operators and calculations

Arithmetic operators work on numbers. Addition and subtraction combine amounts; multiplication scales an amount; / divides and returns a float. // is floor division, % gives the remainder, and ** raises a number to a power.

Python does multiplication and division before addition and subtraction. Parentheses tell Python which operation to do first. For example, 2 + 3 * 4 is 14, while (2 + 3) * 4 is 20.

A percentage means a part out of 100. To calculate a discount, multiply the price by percent / 100, then subtract that amount from the price. Round the final result with round(value, 2), not every intermediate step.

**Analogy:** Imagine shopping with a calculator: work out the price after a discount, then add the delivery fee. The order matters.

### Syntax

- `price * percent / 100`: Calculate the amount taken off.
- `price - discount`: Calculate the new price.
- `10 % 3`: Remainder is 1.
- `round(3.456, 2)`: Returns 3.46.

### Worked example

```python
print((10 + 6) / 2)
```


### Trace

- **Original expression:** (10 + 6) / 2 — Parentheses are evaluated first.
- **Addition:** 16 / 2 — Replace the bracketed expression with 16.
- **Division:** 8.0 — The / operator returns a float.

### Common mistakes

- price - percent — A percentage is not an amount of money. Convert it to an amount first.
- 5 / 0 — Division by zero is invalid; check the denominator.

**Career application:** Analysts calculate discounts, revenue and growth rates; scientists calculate normalized features.

### Guided demonstration: Calculate a discount in a reusable function

```python
def reduced_ticket(cost, rate):
    reduction = cost * rate / 100
    result = cost - reduction
    return round(result, 2)

print(reduced_ticket(240, 15))
```

**Output**

```text
204.0
```

- Translate percent into a fraction by dividing by 100. For this ticket, 15% is 0.15.
- Multiply 240 by 0.15 to get 36; subtract 36 from 240 to get 204.
- Return the rounded numeric result, not a formatted currency string. round is not a fixed-decimal display formatter.

## Lab 03 — Conditional statements

A condition is an expression that evaluates to True or False. Use comparisons such as >, <, >=, <=, == and !=. A single = assigns a value; == compares values.

An if statement runs its indented block only when the condition is true. elif tests another condition only if the previous ones failed. else runs when none of the previous conditions are true.

A boundary is the point where a rule changes. If the pass mark is 65, the expression score >= 65 includes 65. Test 64, 65 and 66 rather than testing only high marks.

**Analogy:** Imagine a traffic light. If it is green, go; otherwise, wait. A program can make a similar choice using a rule.

### Syntax

- `if score >= 65:`: Test the condition; the colon starts a block.
- `    print('pass')`: Indented instructions belong to the true branch.
- `else:`: Run the alternative if the condition is false.
- `score == 65`: Check equality, not assignment.

### Worked example

```python
score = 65
if score >= 65:
    print('pass')
else:
    print('retry')
```


### Trace

- **Input:** score = 65 — Start with the mark.
- **Decision:** 65 >= 65 → True — The boundary is included.
- **True branch:** pass — The indented if block runs.
- **Finish:** else skipped — Only one branch runs.

### Common mistakes

- if score = 65: — Use == for equality, or >= for a minimum.
- score > 65 — This excludes exactly 65. Check the boundary.

**Career application:** Data analysts classify outcomes; data engineers route records to valid or invalid processing queues.

### Guided demonstration: Translate a rule into code

```python
def entry_allowed(age):
    if age >= 18:
        return 'allowed'
    else:
        return 'wait'

print(entry_allowed(18))
print(entry_allowed(17))
```

**Output**

```text
allowed
wait
```

- Identify the input, the cutoff and the two possible output strings.
- The >= comparison includes equality, so exactly 18 follows the first branch.
- Because return exits the function, the chosen branch determines the final value. Keep the result strings exactly as the contract specifies.

## Lab 04 — Loops and iterations

A loop repeats an instruction. A for loop visits the items of a collection one at a time. The current item is assigned to the loop variable, and the indented body runs for that item.

An accumulator is a variable that remembers a running result. Start a total at zero before the loop. For each item, total += number means total = total + number. When the loop ends, the final total is ready.

range(3) produces 0, 1 and 2, not 3. A while loop repeats while a condition remains true; it needs a way to stop. Use for when you already know the items to visit. Empty lists cause a for loop body to run zero times.

**Analogy:** Imagine counting apples from five baskets. Keep a running total as you visit each basket instead of starting again each time.

### Syntax

- `for number in numbers:`: Visit each item; number is the current item.
- `    total += number`: Add the item to the running total.
- `range(3)`: Visit 0, 1 and 2.
- `return total`: Return the result after the loop, inside a function.

### Worked example

```python
total = 0
for n in [2, 4, 6]:
    total += n
print(total)
```


### Trace

- **Start:** [3, 5, 2, 4, 6] · total = 0 — Start with an empty total.
- **Iteration 1:** 0 + 3 = 3 — Take the first number.
- **Iteration 2:** 3 + 5 = 8 — Keep the previous total and add five.
- **Iteration 3:** 8 + 2 = 10 — Add two.
- **Iteration 4:** 10 + 4 = 14 — Add four.
- **Iteration 5:** 14 + 6 = 20 — Add six.
- **End:** total = 20 — All five items have been visited.

### Common mistakes

- total = 0 inside the loop — This resets the accumulator every time. Initialize before the loop.
- return inside the loop — The function may end after one item. Return after all items.
- Missing colon or indentation — Use a colon and indent the repeated instructions.

**Career application:** Analysts process many rows of transactions; data engineers process batches of records.

### Guided demonstration: Turn a loop into a function

```python
def count_apples(baskets):
    running = 0
    for apples in baskets:
        running += apples
    return running

print(count_apples([3, 5, 2, 4, 6]))
print(count_apples([]))
```

**Output**

```text
20
0
```

- The input is a list. The accumulator starts at zero before the loop.
- The loop takes one number at a time; the total after each basket is 3, 8, 10, 14, 20.
- Return outside the indented loop body. Empty input has no iterations and keeps zero; negative values subtract naturally.

## Lab 05 — Lists, tuples and sets

A list is an ordered collection. Use square brackets, e.g. [3, 1, 3]. It can contain duplicates and can be changed with append or assignment. Python starts indexing at zero.

A tuple is ordered but cannot be changed after creation. A set stores distinct hashable items and does not promise a useful order. Sets are helpful for removing duplicates or testing membership.

Use set(values) to remove duplicate values, then sorted(...) to produce an ordered list. A set itself is not a list, and an empty set is set(), not {}.

**Analogy:** A shopping list has an order, a fixed address can be a tuple, and a guest list with no repeated names behaves like a set.

### Syntax

- `values[0]`: Read the first list element.
- `values.append(4)`: Add a value to the end of a list.
- `(3, 1, 3)`: A tuple.
- `sorted(set(values))`: Remove repeats and return a sorted list.

### Worked example

```python
print(sorted(set([3, 1, 3])))
```


### Trace

- **List:** [3, 1, 3] — The value 3 appears twice.
- **Set:** {1, 3} — Each distinct value appears once; order is not guaranteed.
- **Sorted list:** [1, 3] — Sort and return a list.

### Common mistakes

- set()[0] — A set does not support positional indexing. Convert or sort first.
- {} — This creates an empty dictionary; use set() for an empty set.

**Career application:** Data engineers find unique identifiers; analysts organize category lists.

### Guided demonstration: Collect unique room numbers

```python
def room_numbers(rooms):
    distinct = set(rooms)
    ordered = sorted(distinct)
    return ordered

print(room_numbers([8, 3, 8, 5]))
```

**Output**

```text
[3, 5, 8]
```

- A set removes repeated values. It does not preserve the order of a list.
- sorted takes the distinct values and returns a new list in ascending order.
- Even an empty collection produces an empty list, so there is no need to invent a special default value.

## Lab 06 — Dictionaries and nested data

A dictionary stores key-value pairs. Keys are unique and must be hashable, such as strings or integers. Values can be numbers, lists or even other dictionaries.

Use d[key] when you know the key exists. Use d.get(key, default) when it might be missing. A nested structure can represent a list of participant records, each containing a team field.

To count categories, start with an empty dictionary. Visit each item, read its category and add one to the old count. If the category is new, get(category, 0) returns zero.

**Analogy:** Think of a contact book: you look up a name and retrieve its phone number. A dictionary uses keys to find values.

### Syntax

- `{'team': 'Cloud'}`: A record with one field.
- `record['team']`: Retrieve the team field.
- `counts.get(team, 0)`: Read the current count, or zero.
- `counts[team] = value`: Store or replace the count.

### Worked example

```python
counts = {}
for team in ['Cloud', 'Cloud', 'Data']:
    counts[team] = counts.get(team, 0) + 1
print(counts)
```


### Trace

- **Start:** {} — No teams counted yet.
- **First Cloud:** {'Cloud': 1} — The missing count defaults to zero.
- **Second Cloud:** {'Cloud': 2} — Increment the existing count.
- **Data:** {'Cloud': 2, 'Data': 1} — Add a new key.

### Common mistakes

- counts[team] += 1 for a new key — A missing key raises KeyError. Use get with a default.
- Using a list as a key — Lists are not hashable; use a suitable immutable key.

**Career application:** Analysts count transactions by category; engineers map IDs to lookup values.

### Guided demonstration: Count categories inside records

```python
def count_genres(books):
    counts = {}
    for book in books:
        genre = book['genre']
        counts[genre] = counts.get(genre, 0) + 1
    return counts

print(count_genres([{'genre':'Science'}, {'genre':'Art'}, {'genre':'Science'}]))
```

**Output**

```text
{'Science': 2, 'Art': 1}
```

- The input is a list of dictionaries. Each book is one dictionary and its genre is a key.
- Read the genre from the current book. For a new genre get(..., 0) supplies zero; for a known genre it supplies the current count.
- Update the dictionary then repeat. Return the dictionary, which remains empty when there are no books.

## Lab 07 — Functions and exception handling

A function groups instructions under a name. def declares it; parameters are names for incoming values. Call the function with arguments. return gives the result back to the caller, while print only displays something.

Exceptions are errors that occur while code runs. A try block attempts an operation, and except handles a specified error. int('x') raises ValueError because the text is not a valid integer.

Handle predictable errors close to the operation that may fail. Returning None can represent invalid input if your contract says so. Avoid catching every exception blindly because that hides programming mistakes.

**Analogy:** A function is like a small appliance: put in ingredients, follow a recipe, and receive a result. If the ingredients are invalid, handle the problem safely.

### Syntax

- `def parse(text):`: Declare a function with one parameter.
- `try:`: Attempt the conversion.
- `except ValueError:`: Handle a conversion failure.
- `return None`: Return an explicit missing result.

### Worked example

```python
def parse(text):
    try:
        return int(text)
    except ValueError:
        return None
print(parse('x'))
```


### Trace

- **Call:** parse('x') — Pass text into the function.
- **Attempt:** int('x') — Python cannot convert this string.
- **Handle:** ValueError → except — The matching handler runs.
- **Return:** None — The caller receives a missing result.

### Common mistakes

- print(result) instead of return — A caller cannot use a printed value as a returned result.
- except: pass — This hides unexpected errors. Catch the specific exception.

**Career application:** Data engineers build reusable parsers; analysts write repeatable calculations.

### Guided demonstration: Handle invalid number text

```python
def read_seats(value):
    try:
        number = int(value)
        return number
    except ValueError:
        return None

print(read_seats('15'))
print(read_seats('unknown'))
```

**Output**

```text
15
None
```

- The conversion may fail, so put it inside try.
- When int receives invalid integer text, Python raises ValueError and jumps to the corresponding handler.
- Return the actual Python None for failed conversion. In JSON this is written null. Do not return the word 'None' in quotes.

## Lab 08 — Integrated programming challenge

Break a problem into small questions before writing code: what is the input, what output is expected, and what edge cases need handling? A list can hold marks; a dictionary can return several results together.

To find a mean, divide the sum by the number of observations. When the list is empty there is no mean, so return None rather than dividing by zero. To count passes, use a condition for each mark.

A list comprehension creates a new list by iterating and optionally filtering. You can count matching items with len. Write separate small tests for normal, empty and boundary input.

**Analogy:** Imagine preparing a class report: count learners, calculate the class average and count passes. Each task uses a skill you have already learned.

### Syntax

- `len(marks)`: Number of marks.
- `sum(marks) / len(marks)`: Mean when the list is nonempty.
- `[m for m in marks if m >= 65]`: Keep only passing marks.
- `{'count': n, 'mean': average}`: Return named results.

### Worked example

```python
marks = [60, 70, 80]
print(len([m for m in marks if m >= 65]))
```


### Trace

- **Input:** [60, 70, 80] — Three marks.
- **Filter:** [70, 80] — Keep marks at least 65.
- **Count:** 2 — There are two passes.

### Common mistakes

- Divide before checking length — Guard an empty collection first.
- Count with > instead of >= — Use the stated pass threshold exactly.

**Career application:** Analysts combine several measures into one report; scientists build repeatable summary functions.

### Guided demonstration: Combine counts, mean and a rule

```python
def review_temperatures(values):
    count = len(values)
    average = round(sum(values) / count, 2) if count else None
    warm = len([v for v in values if v >= 25])
    return {'count': count, 'average': average, 'warm': warm}

print(review_temperatures([20, 25, 30]))
```

**Output**

```text
{'count': 3, 'average': 25.0, 'warm': 2}
```

- Break the problem into three outputs rather than trying to calculate everything at once.
- Use if count to prevent division by zero. The expression chooses None when the collection is empty.
- The list comprehension filters temperatures using the inclusive cutoff. len counts the matching values; the dictionary combines the results.

## Lab 09 — Creating NumPy arrays

NumPy is a library for numerical computing. import numpy as np creates a short name for the library. np.array turns a list or nested lists into an ndarray.

A one-dimensional array has one axis, a two-dimensional array has rows and columns. shape is a tuple giving the length of each axis, size is the total number of elements and dtype describes the stored type.

For a rectangular nested list, each inner list is a row and every row has the same length. Convert the shape tuple to a plain list if the output contract asks for a list.

**Analogy:** Think of a spreadsheet grid. A row is one record and columns store different measurements. An array is a numerical grid Python can calculate with efficiently.

### Syntax

- `import numpy as np`: Import the numerical library.
- `np.array([[1, 2], [3, 4]])`: Create a 2 by 2 array.
- `a.shape`: Dimensions as a tuple.
- `list(a.shape)`: Convert the dimensions to a Python list.

### Worked example

```python
import numpy as np
print(np.array([[1,2],[3,4]]).shape)
```


### Trace

- **Rows:** [1, 2] | [3, 4] — There are two rows.
- **Columns:** 2 entries in each row — There are two columns.
- **Shape:** (2, 2) — Rows first, then columns.

### Common mistakes

- Confusing size with shape — Size is 4 here; shape is (2, 2).
- Unequal row lengths — Use rectangular rows for a 2D numerical array.

**Career application:** Scientists store matrices of features; engineers handle numerical batches.

### Guided demonstration: Build a matrix and read its dimensions

```python
import numpy as np

def dimensions(grid):
    matrix = np.array(grid)
    return list(matrix.shape)

print(dimensions([[4, 5, 6], [7, 8, 9]]))
```

**Output**

```text
[2, 3]
```

- Import NumPy before using np.array. Every inner list represents one row.
- The matrix has two rows and three columns; shape returns (2, 3).
- list converts the shape tuple into the requested list. Do not confuse the shape with size, which is six.

## Lab 10 — Indexing, slicing and filtering

An index identifies a position; NumPy starts at zero. a[0] selects the first element. For a 2D array a[row, column] selects a cell.

A slice a[start:stop] selects a range including start but excluding stop. Omitting start begins at zero; omitting stop goes to the end.

A Boolean mask is an array of True and False values made by comparing each element to a condition. a[a > 5] returns only matching values. Call .tolist() to return a regular Python list.

**Analogy:** Imagine a line of numbered lockers. Indexing opens one locker, slicing opens a range, and filtering opens only lockers that satisfy a rule.

### Syntax

- `a[0]`: First element.
- `a[:2]`: First two elements.
- `a > 5`: Build a Boolean mask.
- `a[a > 5].tolist()`: Select and convert matching values.

### Worked example

```python
import numpy as np
a = np.array([2,7,4,9])
print(a[a > 5])
```


### Trace

- **Input:** [2, 7, 4, 9] — Four values to inspect.
- **Mask:** [False, True, False, True] — Each value is compared with 5.
- **Select:** [7, 9] — Keep only true positions.

### Common mistakes

- a = 5 — This assigns a value; it does not compare elements.
- a[2] for first two values — Use a[:2], because a[2] selects only the third element.

**Career application:** Scientists select observations meeting criteria; analysts filter records before calculating summaries.

### Guided demonstration: Create a mask, then select

```python
import numpy as np

def high_readings(readings, limit):
    a = np.array(readings)
    mask = a > limit
    return a[mask].tolist()

print(high_readings([4, 8, 3, 9], 6))
```

**Output**

```text
[8, 9]
```

- Convert the input to an array. The comparison produces one Boolean for each element.
- The mask is [False, True, False, True]; apply it with square brackets to keep true positions.
- tolist converts the NumPy result into ordinary Python values. Strictly greater excludes values exactly at the limit.

## Lab 11 — Array operations and broadcasting

Vectorized operations apply arithmetic to entire arrays without explicitly writing a Python loop. Multiplying an array by a number scales every element.

Broadcasting lets NumPy combine compatible shapes. A scalar is a single value that can be combined with any element of an array. Two arrays can combine elementwise when their shapes are compatible; compare dimensions from the right, with equal sizes or size 1.

Python lists behave differently: [1,2] * 2 repeats the list. NumPy arrays multiply the numbers. Convert results to a regular list when returning them to a JSON-based test.

**Analogy:** Imagine applying the same 10% increase to every price on a shelf. You need not calculate each price separately.

### Syntax

- `a * 2`: Multiply every element by two.
- `a + 3`: Add three to every element.
- `a * b`: Elementwise product for compatible arrays.
- `a.tolist()`: Return a normal list.

### Worked example

```python
import numpy as np
print(np.array([1,2,3]) * 2)
```


### Trace

- **Input:** [1, 2, 3] — A numerical array.
- **Broadcast:** × 2 · × 2 · × 2 — Apply the same scalar to each cell.
- **Output:** [2, 4, 6] — Each element doubles.

### Common mistakes

- [1, 2] * 2 — A Python list repeats; convert to ndarray before numerical multiplication.
- Incompatible array shapes — Inspect shape before combining arrays.

**Career application:** Scientists scale features; engineers transform numerical columns efficiently.

### Guided demonstration: Scale a whole collection

```python
import numpy as np

def convert_lengths(lengths, multiplier):
    array = np.array(lengths)
    result = array * multiplier
    return result.tolist()

print(convert_lengths([2, 5, 8], 10))
```

**Output**

```text
[20, 50, 80]
```

- Create a numerical ndarray rather than multiplying a normal Python list.
- The scalar 10 is broadcast across all three entries; every entry is multiplied individually.
- Return a regular list. An empty numerical array remains empty after multiplication.

## Lab 12 — Numerical statistics

The arithmetic mean is the total divided by the number of values. It uses every value and may be influenced by unusually large or small observations.

Population standard deviation measures spread. First find the mean, then square each distance from the mean, average those squared distances and take the square root. A standard deviation of zero means all values are equal.

NumPy mean and std calculate these measures. Use ddof=0 for population standard deviation; ddof=1 is a different convention used for sample estimates. Check empty inputs before calculating and round the final results.

**Analogy:** Imagine measuring the heights of a group. The mean describes a central height; the standard deviation describes how spread out the heights are.

### Syntax

- `np.mean(values)`: Compute the mean.
- `np.std(values, ddof=0)`: Population standard deviation.
- `round(float(result), 2)`: Round the final number.
- `if len(values) == 0:`: Handle empty input before calculating.

### Worked example

```python
import numpy as np
print(np.mean([2,4,6]))
```


### Trace

- **Values:** 2, 4, 6 — Three measurements.
- **Mean:** (2 + 4 + 6) / 3 = 4 — Find the center.
- **Squared distances:** 4, 0, 4 — Distances are -2, 0, 2; square each.
- **Spread:** √(8/3) ≈ 1.63 — Population standard deviation.

### Common mistakes

- np.std([], ddof=0) — There are no measurements. Handle empty data explicitly.
- Round each intermediate calculation — Keep precision until the final result.

**Career application:** Analysts compare performance variation; scientists measure feature distributions.

### Guided demonstration: Summarize a small population

```python
import numpy as np

def describe_heights(values):
    if len(values) == 0:
        return {'average': None, 'spread': None}
    a = np.array(values)
    return {'average': round(float(a.mean()), 2),
            'spread': round(float(a.std(ddof=0)), 2)}

print(describe_heights([10, 14]))
```

**Output**

```text
{'average': 12.0, 'spread': 2.0}
```

- Check length first. Empty input has no average or spread.
- The mean is 12. Each distance from the mean has magnitude two, so the population standard deviation is also two.
- ddof=0 uses the population formula. Convert NumPy scalars to plain float, then round the final answers.

## Lab 13 — Project performance analysis

A two-dimensional matrix can store projects in rows and evaluation criteria in columns. Decide which dimension represents a record before aggregating.

axis=0 reduces the row dimension and produces one result per column. axis=1 reduces the column dimension and produces one result per row.

Use mean(axis=1) for project means, round the output and convert it to a list. Keep the meaning of rows and columns documented.

**Analogy:** A school marks table has one learner per row and one subject per column. A row average gives each learner's mean mark.

### Syntax

- `a.shape`: Inspect rows and columns.
- `a.mean(axis=1)`: One mean for each row.
- `a.mean(axis=0)`: One mean for each column.
- `a.mean(axis=1).round(2).tolist()`: Round and return a regular list.

### Worked example

```python
import numpy as np
print(np.array([[10,20],[30,40]]).mean(axis=1))
```


### Trace

- **Matrix:** 10  20 | 30  40 — Two projects, two criteria each.
- **Row 1:** (10 + 20) / 2 = 15 — Average first project.
- **Row 2:** (30 + 40) / 2 = 35 — Average second project.
- **Result:** [15, 35] — One result per project.

### Common mistakes

- Using axis=0 for row means — This produces column means instead. Draw the matrix.
- Returning an ndarray — Convert to a plain list for the required output.

**Career application:** Analysts summarize evaluation scores; scientists reduce feature matrices.

### Guided demonstration: Summarize each row of a matrix

```python
import numpy as np

def learner_averages(marks):
    a = np.array(marks)
    result = a.mean(axis=1)
    return result.round(2).tolist()

print(learner_averages([[50, 70], [80, 100], [60, 60]]))
```

**Output**

```text
[60.0, 90.0, 60.0]
```

- Each row represents one learner, each column one subject.
- axis=1 reduces the columns within each row, producing three means. axis=0 instead produces two subject means.
- Round the result array and call tolist so the caller gets one ordinary number per learner.

## Lab 14 — Series and DataFrames

Pandas is a library for working with labelled tabular data. A Series contains values with an index. A DataFrame contains rows and named columns, often with different types per column.

Create a DataFrame from a dictionary of columns or a list of record dictionaries. Every record is a row. df['name'] selects a Series, while df[['name']] selects a one-column DataFrame.

Use df.shape to see dimensions, df.columns to see labels, and .tolist() on a Series to get regular Python values. Handle an empty record list before selecting a column that might not exist.

**Analogy:** A spreadsheet has many named columns. A Series is one column; a DataFrame is the whole table.

### Syntax

- `import pandas as pd`: Import pandas.
- `pd.DataFrame(records)`: Build a table from records.
- `df['name']`: Select one column.
- `df['name'].tolist()`: Return a list of column values.

### Worked example

```python
import pandas as pd
df = pd.DataFrame({'name':['Ada','Sam'],'score':[82,65]})
print(df.shape)
```


### Trace

- **Records:** {'name':'Ada'}, {'name':'Sam'} — Each dictionary represents one row.
- **Table:** name | Ada | Sam — Create a single named column.
- **Select:** ['Ada', 'Sam'] — Retrieve the column as a list.

### Common mistakes

- df.name() — Column selection is not a function call. Use square brackets.
- Select a missing column — Check available columns or handle the empty case first.

**Career application:** Analysts inspect spreadsheets and reports; data engineers prepare structured tables.

### Guided demonstration: Extract one field from a table

```python
import pandas as pd

def book_titles(records):
    if not records:
        return []
    table = pd.DataFrame(records)
    return table['title'].tolist()

print(book_titles([{'title':'Chemistry'}, {'title':'Python'}]))
```

**Output**

```text
['Chemistry', 'Python']
```

- A list of dictionaries is a collection of records. Pandas turns those records into rows with named columns.
- Select the title column with brackets. It is a Series; tolist produces a regular list.
- If records is empty, return [] before selecting a column. The empty table may have no title column.

## Lab 15 — Importing and exporting datasets

CSV means comma-separated values. The first row usually contains column names, and the following rows contain data. CSV stores text, so the reader may infer types; check those types after loading.

pd.read_csv accepts a file path or a file-like object. StringIO lets you treat a string as an open text file, which is useful in a browser-based lab without local files.

Use df.shape[0] or len(df) to count data rows, excluding the header. Export a DataFrame with to_csv(index=False) when you do not want an extra index column.

**Analogy:** A CSV file is like a notebook with one record per line and commas dividing the fields. A reader turns the notebook into a table.

### Syntax

- `from io import StringIO`: Import an in-memory text stream.
- `pd.read_csv(StringIO(text))`: Read CSV text as a table.
- `len(df)`: Count rows.
- `df.to_csv(index=False)`: Export without the row index.

### Worked example

```python
import pandas as pd
from io import StringIO
print(pd.read_csv(StringIO('x\n1\n2')).shape)
```


### Trace

- **CSV text:** x\n1\n2 — The first line is the header.
- **Parsed table:** x | 1 | 2 — There are two observations.
- **Shape:** (2, 1) — Two rows and one column.

### Common mistakes

- Counting the header as a data row — The reader uses it as the column name by default.
- Using pd.to_csv — Export using the DataFrame method df.to_csv.

**Career application:** Data engineers import files into pipelines; analysts export processed tables.

### Guided demonstration: Read a small CSV and count observations

```python
import pandas as pd
from io import StringIO

def count_books(csv_text):
    table = pd.read_csv(StringIO(csv_text))
    return len(table)

print(count_books('title,year\nBook A,2021\nBook B,2024\n'))
print(count_books('title,year\n'))
```

**Output**

```text
2
0
```

- The \n characters represent line breaks. The first line names two columns, title and year.
- StringIO behaves like an open text file; pandas reads the text and interprets the first line as column labels.
- len(table) counts observations, not the header. A header-only CSV is a table with zero observations.

## Lab 16 — Exploring and inspecting data

Data inspection is an initial check, not cleaning. Find the number of rows and columns, column types, missing cells, repeated records and sample values. Record what you find.

df.head() shows a few rows, df.info() describes columns and types, and df.describe() summarizes numeric data. df.isna() produces a Boolean table that marks missing cells.

Summing a Boolean mask counts True values. df.isna().sum() counts missing cells per column; summing again produces the overall number. Empty tables have zero rows and zero missing cells.

**Analogy:** Before cooking, check your ingredients. Before analysis, inspect the dataset so that missing or duplicated values do not surprise you.

### Syntax

- `df.shape`: Rows and columns.
- `df.isna().sum()`: Missing cells per column.
- `df.isna().sum().sum()`: Total missing cells.
- `df.duplicated().sum()`: Count repeated rows beyond the first.

### Worked example

```python
import pandas as pd
df = pd.DataFrame({'x':[1,None,1]})
print(df.isna().sum())
```


### Trace

- **Data:** [1, None, 1] — Three rows in column x.
- **Missing mask:** [False, True, False] — Only the second cell is missing.
- **Summary:** rows = 3 · missing = 1 — A quality problem is recorded before changing anything.

### Common mistakes

- Treat all missing cells as zero — Missing means unknown, not necessarily zero.
- Clean before inspecting — Record the original problems and counts first.

**Career application:** Analysts check whether data can support conclusions; engineers monitor incoming data quality.

### Guided demonstration: Count rows and missing cells

```python
import pandas as pd

def survey_summary(records):
    table = pd.DataFrame(records)
    return {'responses': len(table),
            'missing_cells': int(table.isna().sum().sum())}

print(survey_summary([{'age':20,'town':None}, {'age':None,'town':'Mbombela'}]))
```

**Output**

```text
{'responses': 2, 'missing_cells': 2}
```

- Construct a DataFrame from the two records. There are two rows and two columns.
- isna marks missing cells. The first sum counts them per column; the second sum adds all those counts.
- Convert the count to a Python int for a plain returned dictionary. An empty table gives zero rows and missing cells.

## Lab 17 — Selecting, filtering and sorting

Filtering keeps rows that satisfy a condition. A comparison such as df['score'] >= 65 produces a Boolean Series. Put that Series inside df[...] to select matching rows.

Sorting changes the order of rows without deciding which rows qualify. sort_values('score') orders by score ascending by default; ascending=False reverses the order.

Separate the filtering rule from the sorting rule. Check equality at the minimum and handle empty data. Select the score column and convert it to a list when the required result is a list.

**Analogy:** Imagine selecting learners who qualify for an award and then arranging them from lowest to highest mark.

### Syntax

- `df['score'] >= 65`: Make a qualifying mask.
- `df[mask]`: Keep the qualifying rows.
- `df.sort_values('score')`: Sort rows by score.
- `df['score'].tolist()`: Convert selected scores to a list.

### Worked example

```python
import pandas as pd
df = pd.DataFrame({'score':[80,60,90]})
print(df[df['score'] >= 65].sort_values('score'))
```


### Trace

- **Scores:** 80, 60, 90 — Three original values.
- **Mask:** True, False, True — Keep scores at least 65.
- **Selected:** 80, 90 — The score 60 is removed.
- **Sorted:** [80, 90] — Return scores in ascending order.

### Common mistakes

- Using > for an inclusive cutoff — Use >= when the cutoff itself qualifies.
- Sort instead of filter — Sorting does not remove unqualified rows.

**Career application:** Analysts rank qualifying records; scientists select training examples.

### Guided demonstration: Filter and order a numeric column

```python
import pandas as pd

def available_stock(amounts, minimum):
    table = pd.DataFrame({'quantity': amounts})
    selected = table[table['quantity'] >= minimum]
    ordered = selected.sort_values('quantity')
    return ordered['quantity'].tolist()

print(available_stock([12, 3, 9, 6], 6))
```

**Output**

```text
[6, 9, 12]
```

- Build a named column even for an empty input list.
- The mask compares each quantity with the inclusive minimum. Keep only true rows.
- Sort the filtered table by quantity, then extract the column as a list. The result includes the value exactly at six.

## Lab 18 — Grouping and aggregation

Grouping splits a table into groups with the same key, such as team. Aggregation summarizes each group with a count, sum, mean, minimum or maximum.

Pandas groupby separates the groups, then selecting a numeric column and applying mean calculates an average for each group. The result is often a Series with group labels as its index.

Use .round(2) on numeric group results and .to_dict() to return a dictionary. Check missing group labels and empty inputs rather than silently treating missing values as a real category.

**Analogy:** Imagine sorting receipts into envelopes by shop. Add or average the amounts inside each envelope to compare the shops.

### Syntax

- `df.groupby('team')`: Group records by team.
- `['score'].mean()`: Average score in each group.
- `.round(2)`: Round each final average.
- `.to_dict()`: Return named group results.

### Worked example

```python
import pandas as pd
df = pd.DataFrame({'team':['A','A','B'],'score':[10,20,30]})
print(df.groupby('team')['score'].mean())
```


### Trace

- **Records:** A:10 · A:20 · B:30 — Three observations.
- **Groups:** A → [10,20] | B → [30] — Separate observations by team.
- **Means:** A:15 · B:30 — Average within each group.

### Common mistakes

- Average all scores before grouping — That produces an overall average, not a team average.
- Confusing count and sum — Count observations with count/size; sum adds values.

**Career application:** Analysts compare departments; engineers create aggregate reporting tables.

### Guided demonstration: Average by category

```python
import pandas as pd

def average_cost_by_shop(records):
    if not records:
        return {}
    table = pd.DataFrame(records)
    averages = table.groupby('shop')['cost'].mean()
    return averages.round(2).to_dict()

print(average_cost_by_shop([{'shop':'East','cost':20}, {'shop':'West','cost':30}, {'shop':'East','cost':40}]))
```

**Output**

```text
{'East': 30.0, 'West': 30.0}
```

- Group by the shop label before calculating. The East group contains 20 and 40; West contains 30.
- Select the numeric cost Series within each group and calculate mean.
- Round the averages and turn the indexed Series into a dictionary. Return {} for no records.

## Lab 19 — Transforming columns

A derived column is calculated from existing columns. Pandas performs arithmetic on whole Series, matching their indexes. A multiplication of quantity and price gives row-level revenue.

Assign the result to a new named column with df['revenue'] = .... The original fields remain available so a reviewer can trace the calculation.

Round only after calculating revenue. Keep missing values visible unless a documented rule says how to handle them. Return a list in the same record order when the task requires it.

**Analogy:** A shop receipt lists quantity and unit price. The total is a new column calculated from the other two.

### Syntax

- `df['quantity'] * df['price']`: Calculate revenue for each row.
- `df['revenue'] = result`: Create a named derived column.
- `df['revenue'].round(2)`: Round final revenue values.
- `df['revenue'].tolist()`: Convert the result.

### Worked example

```python
import pandas as pd
df = pd.DataFrame({'price':[10,20]})
df['total'] = df['price'] * 2
print(df['total'])
```


### Trace

- **Unit prices:** 10, 20 — Two records.
- **Multiplier:** 2 for each price — Apply the vectorized calculation.
- **New column:** 20, 40 — Store both calculated values.

### Common mistakes

- Overwrite raw input columns unnecessarily — Create a separate derived column for traceability.
- Multiply string values — Check that quantity and price are numeric first.

**Career application:** Analysts calculate revenue and margins; data engineers create derived fields.

### Guided demonstration: Calculate a derived field from two columns

```python
import pandas as pd

def journey_cost(records):
    if not records:
        return []
    table = pd.DataFrame(records)
    table['cost'] = table['km'] * table['rate']
    return table['cost'].round(2).tolist()

print(journey_cost([{'km':5,'rate':2.5}, {'km':10,'rate':3}]))
```

**Output**

```text
[12.5, 30.0]
```

- Create a table containing both numeric input fields.
- Pandas multiplies km and rate row by row; the result goes into a new cost column.
- Keep the original columns for checking. Round only the result and return values in original row order.

## Lab 20 — Detecting data-quality problems

Data quality describes whether data is fit for its purpose. A valid record must satisfy the rules for its fields: correct type, allowed values, range, uniqueness and relationships.

A range rule can be written as 0 <= rate <= 100. Values outside the range are invalid even if they are numbers. The not operator reverses a condition.

Use a loop or list comprehension to collect violations in original order. Detect problems before changing the data. Record the rule, affected rows and the chosen treatment.

**Analogy:** Imagine checking a thermometer or a form: a value might be present but still impossible, such as attendance of 105%.

### Syntax

- `0 <= rate <= 100`: Check the inclusive valid range.
- `not condition`: Reverse the Boolean result.
- `[r for r in rates if not 0 <= r <= 100]`: Collect invalid rates.

### Worked example

```python
rates = [80, 105, -2, 0]
print([r for r in rates if not 0 <= r <= 100])
```


### Trace

- **Input:** 80 | 105 | -2 | 0 — Four attendance values.
- **Validation:** valid | invalid | invalid | valid — Zero is allowed; negative and above 100 are not.
- **Flagged:** [105, -2] — Keep evidence of the invalid values.

### Common mistakes

- Clamp values without recording them — This hides quality problems. Flag first and document the rule.
- Use 0 < rate < 100 — This incorrectly rejects valid boundary values.

**Career application:** Data engineers reject malformed input; analysts avoid misleading summaries.

### Guided demonstration: Flag impossible percentages

```python
def invalid_humidity(values):
    problems = []
    for value in values:
        if not 0 <= value <= 100:
            problems.append(value)
    return problems

print(invalid_humidity([0, 103, 45, -4, 100]))
```

**Output**

```text
[103, -4]
```

- Write the valid rule first: the percentage is between zero and 100 inclusive.
- not reverses the rule. Add only invalid values to a new list and keep their original order.
- Boundary values zero and 100 are valid. Do not fix or replace the invalid values during detection.

## Lab 21 — Handling missing values

Missing values represent information that is unavailable. Python uses None; pandas may represent missing numeric values as NaN and other missing types differently. Use isna() or notna() to check missing values.

Possible treatments include leaving the value missing, excluding it from a calculation or filling it using a justified rule. Never assume a missing value is zero without evidence.

For the mean of known numeric observations, exclude None values, count the remaining observations and divide their total by their count. If none remain, the mean is undefined; return None.

**Analogy:** An unanswered survey question is not the same as an answer of zero. Unknown and zero communicate different things.

### Syntax

- `s.isna()`: Identify missing values.
- `s.dropna()`: Remove missing observations from a Series.
- `x is not None`: Keep known values in a plain Python list.
- `None`: Return when no valid observations exist.

### Worked example

```python
import pandas as pd
s = pd.Series([2,None,4])
print(s.dropna().mean())
```


### Trace

- **Input:** [2, None, 4] — The middle observation is unknown.
- **Known values:** [2, 4] — Exclude the missing value.
- **Mean:** (2 + 4) / 2 = 3 — Divide by two known observations.

### Common mistakes

- Replace None with zero automatically — This changes the mean and may bias the result.
- Use if x to filter — This drops valid zero values too. Check missingness explicitly.

**Career application:** Analysts report missingness; scientists choose defensible imputation strategies.

### Guided demonstration: Calculate a mean without treating unknowns as zero

```python
def average_steps(values):
    known = [x for x in values if x is not None]
    if not known:
        return None
    return round(sum(known) / len(known), 2)

print(average_steps([0, None, 10, 20]))
print(average_steps([None]))
```

**Output**

```text
10.0
None
```

- Build a list of known values using an explicit None check. Zero is known and must remain.
- There are three observations: 0, 10 and 20. Their total is 30 and their mean is ten.
- If all values are missing, return None rather than zero. In JSON, this is null.

## Lab 22 — Handling duplicates

A duplicate can be an identical row or a repeated business key, such as participant_id. Decide what identifies the same entity. Repeated values in another field are not automatically duplicates.

Pandas duplicated identifies repeated records; drop_duplicates removes them based on selected columns. keep='first' retains the first occurrence; keep='last' retains the last.

In this lab the identifier is the duplicate key and the first occurrence is retained. Preserve order unless the task calls for sorting. In real data, conflicting repeated records may need review rather than automatic deletion.

**Analogy:** If the same learner appears twice on a registration sheet, decide which record to keep before counting learners.

### Syntax

- `df.duplicated('id')`: Flag duplicate IDs after their first occurrence.
- `df.drop_duplicates('id', keep='first')`: Retain first records for each ID.
- `df['id'].tolist()`: Return ordered identifiers.

### Worked example

```python
import pandas as pd
df = pd.DataFrame({'id':[1,1,2]})
print(df.drop_duplicates('id'))
```


### Trace

- **Input:** 1 | 1 | 2 — ID 1 repeats.
- **Retention:** keep 1 | remove 1 | keep 2 — Keep the first occurrence.
- **Result:** [1, 2] — One row for each ID.

### Common mistakes

- Use set(ids) when order matters — A set does not guarantee the original order.
- Remove every repeated value — Use a meaningful key; legitimate records may share a category.

**Career application:** Engineers prevent double counting; analysts reconcile unique customer and participant totals.

### Guided demonstration: Keep the first occurrence of each identifier

```python
import pandas as pd

def unique_ticket_numbers(numbers):
    table = pd.DataFrame({'ticket': numbers})
    cleaned = table.drop_duplicates('ticket', keep='first')
    return cleaned['ticket'].tolist()

print(unique_ticket_numbers([7, 3, 7, 2, 3]))
```

**Output**

```text
[7, 3, 2]
```

- Choose ticket as the duplicate key. Repeated values beyond the first occurrence are duplicates for this task.
- drop_duplicates keeps the first record for each key. It does not sort the table.
- Extract the ticket column and return a list. This preserves the first-seen order, unlike a sorted set.

## Lab 23 — Standardizing data and types

Standardization makes equivalent values consistent. For text, strip removes surrounding spaces and lower changes letters to lowercase. Decide the allowed categories before mapping aliases.

Use an explicit dictionary of known aliases. For example, both 'data science' and 'datascience' can map to 'Data Science'. Unknown categories should remain unknown, not be guessed.

Check for None before using string methods. Type conversion is also part of standardization: parse numeric text or dates only when valid, and document failures.

**Analogy:** Different people might write 'Cloud', ' CLOUD ' or 'cloud' on a form. These labels should mean the same thing if they are known aliases.

### Syntax

- `value.strip().lower()`: Normalize spaces and capitalization.
- `aliases.get(normalized)`: Return a known canonical label or None.
- `if value is None:`: Handle missing input first.

### Worked example

```python
print(' DataScience '.strip().lower())
```


### Trace

- **Raw:** ' DataScience ' — The spelling and spaces vary.
- **Strip:** 'DataScience' — Remove surrounding spaces.
- **Lower:** 'datascience' — Normalize case.
- **Map:** Data Science — Look up the approved label.

### Common mistakes

- Call strip on None — Check for missing input first.
- Guess a team for unknown text — Return None and investigate unknown categories.

**Career application:** Engineers standardize input from multiple sources; analysts group equivalent categories correctly.

### Guided demonstration: Map messy text to a known label

```python
def normalize_payment(value):
    if value is None:
        return None
    normalized = value.strip().lower()
    aliases = {'cash': 'Cash', 'card': 'Card', 'bank card': 'Card'}
    return aliases.get(normalized)

print(normalize_payment(' BANK CARD '))
print(normalize_payment('other'))
```

**Output**

```text
Card
None
```

- Check missing input before calling string methods.
- Strip removes outside spaces and lower makes the letters consistent. This produces 'bank card'.
- Look up the normalized key in a dictionary of known aliases; get returns None when a key is absent.

## Lab 24 — Merging and joining tables

A join combines tables using matching keys. A primary key identifies a row uniquely; a foreign key points to a related record. Matching by position can connect unrelated records.

An inner join keeps matched rows only. A left join keeps every left row, adding missing values for unmatched right-side fields. In pandas merge(..., on='id', how='left') expresses this rule.

Check that lookup keys are unique if expecting a many-to-one join. Repeated lookup keys can multiply rows. Preserve input order and turn unmatched scores into None for a JSON-compatible result.

**Analogy:** Imagine two school lists: one has learner IDs, another has marks. Match them by ID rather than by their row positions.

### Syntax

- `left.merge(right, on='id', how='left')`: Keep all left rows and match by ID.
- `validate='many_to_one'`: Require unique right-side keys.
- `lookup.get(identifier)`: Get a matching value or None.

### Worked example

```python
import pandas as pd
left = pd.DataFrame({'id':[1,2]})
right = pd.DataFrame({'id':[1],'score':[80]})
print(left.merge(right,on='id',how='left'))
```


### Trace

- **Left IDs:** 1 | 2 — Keep both left records.
- **Right lookup:** 1 → 80 — Only ID 1 has a score.
- **Match:** 1 → 80 | 2 → missing — A left join preserves ID 2.
- **Result:** [80, null] — Return missing as None in Python.

### Common mistakes

- Join by row number — Match meaningful keys instead.
- Ignore duplicate lookup IDs — Check key uniqueness to prevent row multiplication.

**Career application:** Data engineers integrate systems; analysts combine transactions with customer attributes.

### Guided demonstration: Match records by ID and preserve order

```python
def match_prices(ids, products):
    lookup = {row['id']: row['price'] for row in products}
    return [lookup.get(identifier) for identifier in ids]

print(match_prices([3, 1, 2], [{'id':1,'price':10}, {'id':3,'price':30}]))
```

**Output**

```text
[30, 10, None]
```

- Build a dictionary from unique product IDs to prices. A dictionary comprehension creates one key-value pair per row.
- Visit the requested IDs in their original order. get returns the matched price or None if there is no match.
- This behaves like a left lookup for unique right-side IDs. In pandas, merge(..., how='left', validate='many_to_one') checks cardinality; missing numeric values may become NaN, so convert them to None before returning plain values.

## Lab 25 — Integrated data-cleaning pipeline

A cleaning pipeline is a sequence of transformations that can run again on raw data. Preserve the original data; work on a separate copy or create new values.

For text categories, first skip missing entries, strip spaces, normalize case and skip empty strings. Then remove duplicate normalized values while preserving their first appearance.

Validate the output against the stated rules. Document changes with original and resulting counts, and avoid silently changing unfamiliar categories. Running the same pipeline again should produce the same result for the same input.

**Analogy:** Think of a laundry process: separate clothes, wash, dry and check. Cleaning data also follows an ordered, repeatable sequence.

### Syntax

- `x is not None`: Skip missing values.
- `x.strip().lower()`: Normalize valid strings.
- `if cleaned:`: Keep nonempty strings.
- `list(dict.fromkeys(values))`: Deduplicate while preserving insertion order.

### Worked example

```python
raw = [' Cloud ', 'cloud', 'Data']
print(list(dict.fromkeys(x.strip().lower() for x in raw)))
```


### Trace

- **Raw:** ' Cloud ' | 'cloud' | 'Data' — Inconsistent text.
- **Normalize:** cloud | cloud | data — Trim and lowercase.
- **Deduplicate:** cloud | data — Keep first occurrences.
- **Validate:** ['cloud', 'data'] — Confirm two nonempty unique categories.

### Common mistakes

- Overwrite the raw dataset — Keep raw and cleaned data separately.
- Deduplicate before normalizing — Equivalent spellings may survive. Normalize first.

**Career application:** Data engineers automate cleaning pipelines; scientists prepare consistent training data.

### Guided demonstration: Clean values in a consistent order

```python
def tidy_subjects(values):
    clean = []
    for value in values:
        if value is None:
            continue
        text = value.strip().lower()
        if text and text not in clean:
            clean.append(text)
    return clean

print(tidy_subjects([' Maths ', None, 'MATHS', ' ', 'Physics']))
```

**Output**

```text
['maths', 'physics']
```

- Preserve the raw list and build a new list. continue skips the rest of the current loop iteration when the input is missing.
- Normalize before checking duplicates. An empty string is false in a condition, so blank text is skipped.
- Append a value only if it is nonempty and not already present. This keeps the first occurrence order.

## Lab 26 — Bar and line charts

A bar chart compares values for separate categories. Each bar represents a category and its height represents a count or measurement. Start the numerical axis at zero for ordinary bars to avoid misleading comparisons.

A line chart connects observations in a meaningful order, often time. It should not connect unordered categories as if they were a continuous process. Label both axes and give the chart a clear title.

Matplotlib provides plt.bar and plt.plot. Count the categories first, then plot category labels against counts. A numeric test can check the counts but cannot prove the chart is labelled or appropriate.

**Analogy:** A bar chart is like comparing stacks of books by subject. A line chart is like following a temperature reading over time.

### Syntax

- `plt.bar(labels, counts)`: Compare categories with bars.
- `plt.plot(dates, values)`: Show change over an ordered axis.
- `plt.xlabel('Team')`: Label the horizontal axis.
- `plt.ylabel('Count')`: Label the vertical axis.

### Worked example

```python
import matplotlib.pyplot as plt
plt.bar(['A','B'],[2,3])
plt.xlabel('Team')
plt.ylabel('Count')
```


### Trace

- **Data:** A: 2 · B: 3 — Two category counts.
- **Choose chart:** Bar chart — Categories are not a time series.
- **Bars:** A: ██ | B: ███ — Bar length represents count.
- **Label:** Team → Count — Add axis labels and a title.

### Common mistakes

- Connect unrelated categories with a line — Use bars unless there is meaningful order.
- Missing axis labels — Tell the reader exactly what each axis measures.

**Career application:** Analysts communicate category comparisons and trends; engineers produce monitoring charts.

### Guided demonstration: Count categories and make two different charts

```python
import matplotlib.pyplot as plt

def transport_counts(values):
    counts = {}
    for value in values:
        if value is not None:
            counts[value] = counts.get(value, 0) + 1
    return counts

counts = transport_counts(['Bus','Taxi','Bus',None])
print(counts)
plt.bar(list(counts), list(counts.values()))
plt.xlabel('Transport type')
plt.ylabel('Trips')
plt.title('Transport trips')
plt.savefig('transport.png')
plt.close()
plt.plot([1,2,3], [4,6,5], marker='o')
plt.xlabel('Day')
plt.ylabel('Trips')
plt.title('Trips over time')
plt.savefig('trend.png')
plt.close()
```

**Output**

```text
{'Bus': 2, 'Taxi': 1}
Two chart files: transport.png and trend.png
```

- Count categories without missing values. The keys become bar labels; the values become bar heights.
- Label and title the bar chart; save the figure. For a line chart use an ordered variable such as day.
- The browser may not expose saved image files for download. Run plotting code in a local Python notebook if needed and submit a repository containing the actual figure plus the source code.

## Lab 27 — Histograms and distributions

A histogram shows the distribution of numerical data. Divide the numerical axis into intervals called bins, and count how many observations fall into each interval. Adjacent bars represent adjacent numerical ranges.

A boundary must have a consistent rule. In a two-bin exercise, values below 50 go into one bin, and values at least 50 go into the other. Exactly 50 must not count twice.

Matplotlib hist accepts explicit bin edges. For a general histogram, choose reasonable edges and label the measurement and frequency. A histogram can reveal spread, clusters or unusual values.

**Analogy:** Imagine sorting test marks into score ranges. A histogram shows how many observations fall into each range.

### Syntax

- `plt.hist(values, bins=[0,2,4])`: Plot frequencies in the specified intervals.
- `value < 50`: Select the lower group.
- `value >= 50`: Select the upper group.

### Worked example

```python
import matplotlib.pyplot as plt
plt.hist([1,2,2,3],bins=[0,2,4])
```


### Trace

- **Values:** 20, 50, 90 — Three observations.
- **Below 50:** 20 → 1 — One value falls below 50.
- **At least 50:** 50, 90 → 2 — Two values meet the cutoff.
- **Frequency:** Below: █ | At least: ██ — Bin counts are [1, 2].

### Common mistakes

- Count 50 in both bins — Use non-overlapping conditions.
- Use a bar chart of raw numeric categories for a distribution — Group numerical values into meaningful intervals.

**Career application:** Scientists inspect feature distributions; analysts compare score or delivery-time distributions.

### Guided demonstration: Count observations in two intervals

```python
import matplotlib.pyplot as plt

def temperature_bins(values):
    lower = 0
    upper = 0
    for value in values:
        if value < 20:
            lower += 1
        else:
            upper += 1
    return [lower, upper]

values = [10, 20, 25, 12]
print(temperature_bins(values))
plt.hist(values, bins=[0,20,30])
plt.xlabel('Temperature')
plt.ylabel('Frequency')
plt.title('Temperature distribution')
plt.savefig('temperatures.png')
plt.close()
```

**Output**

```text
[2, 2]
Histogram saved as temperatures.png
```

- The counter lower starts at zero and upper starts at zero. Each input enters exactly one branch.
- Exactly 20 enters the upper bin. For the illustrated data, the explicit edges [0,20,30] cover all observations; pick edges that cover your actual dataset.
- A histogram draws adjacent intervals. Label the measurement and frequency and include a saved figure in your evidence.

## Lab 28 — Scatter plots and relationships

A scatter plot uses points to show pairs of numerical measurements. The x-coordinate is one variable and the y-coordinate is the other. Each point represents one observation.

Pairs must refer to the same record. Use zip(xs, ys) to match positions when the inputs represent aligned observations. Remove the entire pair when either value is missing; do not independently filter the two lists.

A pattern may suggest association. Correlation does not prove that one variable causes the other: another factor, bias or chance may explain it. Label axes and report limitations.

**Analogy:** Imagine plotting each learner's study hours and mark as one dot. The dot shows two measurements belonging to the same learner.

### Syntax

- `zip(xs, ys)`: Pair aligned observations.
- `x is not None and y is not None`: Keep only complete pairs.
- `plt.scatter(xs, ys)`: Plot paired values.

### Worked example

```python
import matplotlib.pyplot as plt
plt.scatter([60,80,90],[1,2,3])
```


### Trace

- **Pairs:** (60,1) | (80,2) | (90,3) — Attendance and projects are paired.
- **Coordinates:** x = attendance · y = projects — One point per participant.
- **Pattern:** Higher x often has higher y — This is an association, not proof of causation.

### Common mistakes

- Filter x and y independently — This can misalign observations; filter whole pairs.
- Claim causation from an upward pattern — Report association and possible confounding.

**Career application:** Scientists explore relationships; analysts compare engagement with performance.

### Guided demonstration: Keep complete pairs and plot them

```python
import matplotlib.pyplot as plt

def complete_pairs(hours, marks):
    result = []
    for h, m in zip(hours, marks):
        if h is not None and m is not None:
            result.append([h, m])
    return result

pairs = complete_pairs([2,None,5], [40,70,85])
print(pairs)
plt.scatter([p[0] for p in pairs], [p[1] for p in pairs])
plt.xlabel('Study hours')
plt.ylabel('Mark')
plt.title('Hours and marks')
plt.savefig('scatter.png')
plt.close()
```

**Output**

```text
[[2, 40], [5, 85]]
Scatter figure saved as scatter.png
```

- zip connects values at the same position. It stops at the shorter input, so validate equal lengths in real data.
- Skip the entire pair when either measurement is unknown. Append a list of two values for each complete pair.
- Extract x and y from complete pairs for the plot. An upward pattern is association, not proof that study hours caused the difference.

## Lab 29 — Exploratory data analysis

EDA begins with questions about the data: what does each column represent, how many valid observations exist, and are there missing or unusual values? Look at summaries and plots together.

Count valid values, calculate minima, maxima and typical values, and compare groups where meaningful. Investigate unexpected extremes instead of automatically removing them.

Interpret results in context. A small or unrepresentative sample limits conclusions. State what the data supports and what further evidence is needed. For empty data, return no extrema instead of calling min or max.

**Analogy:** A detective looks for clues before making a conclusion. Exploratory data analysis investigates patterns before choosing a model or making a recommendation.

### Syntax

- `valid = [x for x in values if x is not None]`: Keep known observations.
- `len(valid)`: Count observations.
- `min(valid), max(valid)`: Find the extremes if nonempty.

### Worked example

```python
values = [60,80,90]
print(min(values),max(values),sum(values)/len(values))
```


### Trace

- **Values:** 60, 80, 90 — Three observations.
- **Extremes:** min = 60 · max = 90 — Observe the range.
- **Mean:** 230 / 3 ≈ 76.67 — Describe the center.
- **Interpret:** range = 30 — Explore why values differ; avoid causal claims.

### Common mistakes

- Call min on an empty list — Handle empty input before calculating.
- Remove an extreme without evidence — Investigate and document anomalies first.

**Career application:** Analysts explore operational patterns; scientists decide which questions need deeper modelling.

### Guided demonstration: Summarize known observations before interpreting

```python
def summarize_deliveries(values):
    valid = [x for x in values if x is not None]
    if not valid:
        return {'n': 0, 'lowest': None, 'highest': None}
    return {'n': len(valid), 'lowest': min(valid), 'highest': max(valid)}

print(summarize_deliveries([12,None,30,18]))
```

**Output**

```text
{'n': 3, 'lowest': 12, 'highest': 30}
```

- Inspect and filter missing observations before calculating. Do not drop valid zero.
- Count known measurements, then calculate min and max only when the list is not empty.
- Write two supported findings: three known delivery times were recorded, and the longest known time exceeded the shortest by 18 units. One missing record limits the summary.

## Lab 30 — Communicating analytical findings

A useful finding states the result, the population or sample it describes, and why it matters. Include counts, percentages and the denominator so readers can interpret the size of the result.

A rate is a fraction expressed as a percentage. Count observations that meet the rule and divide by the number of eligible known observations, then multiply by 100. When no valid observations exist, the rate is undefined.

State the limitation: missing observations, small samples or incomplete coverage may change the interpretation. Distinguish observed findings from recommendations and avoid causal claims without suitable evidence.

**Analogy:** Imagine telling a friend that three people passed. That sounds different if there were five learners instead of a hundred. Give the denominator.

### Syntax

- `100 * passes / valid_count`: Calculate a percentage.
- `round(rate, 2)`: Round the reported result.
- `if valid_count == 0:`: Handle the undefined rate.

### Worked example

```python
print(round(100 * 3 / 5, 2))
```


### Trace

- **Evidence:** 3 passes / 5 valid records — Show both counts.
- **Calculate:** 3 ÷ 5 × 100 — Convert the fraction to percent.
- **Report:** 60% of five valid records — State the denominator and limitations.

### Common mistakes

- Report 60% without context — Include sample size and rule.
- Divide by all records including unknowns without justification — Use the eligible denominator stated in the task.

**Career application:** Analysts write evidence-based reports; scientists explain experimental results and uncertainty.

### Guided demonstration: Calculate and explain a percentage

```python
def on_time_percentage(values, cutoff):
    valid = [v for v in values if v is not None]
    if not valid:
        return None
    on_time = len([v for v in valid if v <= cutoff])
    return round(100 * on_time / len(valid), 2)

print(on_time_percentage([8,12,None,10,15], 10))
```

**Output**

```text
50.0
```

- Filter missing observations so the denominator is four known values.
- Two of four deliveries meet the rule of at most ten. For a minimum-threshold task use >= instead of <=.
- Multiply the fraction by 100 and round. Explain the denominator and cutoff: two of four known deliveries were on time; one delivery time was unavailable.

## Lab 31 — Data validation

Validation checks whether data satisfies explicit requirements. For IDs, the requirements in this lesson are positive whole numbers and uniqueness. An empty list satisfies those rules because no invalid ID is present.

Python bool is a subclass of int. isinstance(True, int) returns True, so use type(value) is int when booleans must be excluded. Check positivity and compare the number of unique values to the list length.

Validate before joining or aggregating data. Record failed checks rather than silently deleting invalid rows. Validation is different from cleaning: it reports whether rules hold.

**Analogy:** A ticket scanner checks that each ticket has a real number and is not used twice. Data validation performs similar checks before trusting records.

### Syntax

- `type(value) is int`: Accept actual integers, not bool.
- `value > 0`: Check positivity.
- `len(set(ids)) == len(ids)`: Check uniqueness after validating types.
- `all(conditions)`: Check every item; all([]) is True.

### Worked example

```python
print(type(True) is int)
```


### Trace

- **IDs:** 1 | 2 | True — One boolean appears among integers.
- **Type check:** int | int | bool — True is not accepted as an ID.
- **Decision:** False — The entire list fails validation.

### Common mistakes

- isinstance(x, int) alone — This also accepts booleans. Use the exact type test.
- Only check uniqueness — A unique negative ID still fails positivity.

**Career application:** Engineers validate database keys; analysts reconcile records and prevent invalid joins.

### Guided demonstration: Check identity fields against rules

```python
def valid_ticket_ids(ids):
    for value in ids:
        if type(value) is not int or value <= 0:
            return False
    return len(set(ids)) == len(ids)

print(valid_ticket_ids([5, 2, 9]))
print(valid_ticket_ids([1, True]))
```

**Output**

```text
True
False
```

- Check each element's exact type first. bool is a subclass of int, but type(True) is bool, so this check rejects booleans.
- Check positivity; a nonpositive value fails. The early return avoids calling set on invalid, possibly unhashable values.
- After every item passes, compare list length with set length to check uniqueness. An empty list passes these specific rules.

## Lab 32 — Automated testing

A test compares an actual result to a known expected result. A normal case checks usual behavior, an edge case checks unusual input, and a boundary case checks where the behavior changes.

An assert statement raises AssertionError if its expression is false. Write tests for the function's stated contract, not just for the example that already worked.

Clamping a number keeps it inside a range: below the lower bound becomes the lower bound, above the upper bound becomes the upper bound, and in-range values stay unchanged. Test both boundaries and values outside them.

**Analogy:** Think of checking a calculator with known sums. If it cannot produce the expected result on simple inputs, don't trust it with a difficult one.

### Syntax

- `assert double(0) == 0`: Compare actual and expected output.
- `assert double(3) == 6`: Test normal behavior.
- `min(100, max(0, value))`: One way to clamp to the inclusive range.

### Worked example

```python
def double(x):
    return 2*x
assert double(0) == 0
```


### Trace

- **Case:** double(0) — Choose an edge input.
- **Expected:** 0 — The contract says double the number.
- **Actual:** 0 — The function returns zero.
- **Comparison:** 0 == 0 → pass — The assertion succeeds.

### Common mistakes

- Only test the middle of a range — Include both limits and out-of-range inputs.
- Treat successful browser tests as official competence — Tests are evidence; an assessor must verify the broader work.

**Career application:** Engineers protect data pipelines with automated tests; scientists verify analysis functions.

### Guided demonstration: Test a related bounded function

```python
def limit_temperature(value):
    if value < -10:
        return -10
    if value > 40:
        return 40
    return value

assert limit_temperature(-11) == -10
assert limit_temperature(-10) == -10
assert limit_temperature(40) == 40
assert limit_temperature(41) == 40
assert limit_temperature(15) == 15
print('All checks passed')
```

**Output**

```text
All checks passed
```

- Translate the rule into three cases: below range, above range and inside range.
- Check the lower boundary itself and a value below it, then the upper boundary itself and a value above it.
- assert compares actual and expected outputs. If an assertion fails, investigate the mismatch instead of removing the test. The lab uses different bounds.

## Lab 33 — Modular and reproducible code

Modular code divides a large problem into small functions, each with one clear responsibility. Explicit parameters make inputs visible and return values make outputs reusable.

Avoid changing a caller's data unexpectedly. Build a new list with a comprehension rather than modifying the original when the contract requires a new result.

Reproducibility means that the same input, code and documented dependencies produce the same output. Keep raw data, code, instructions and dependency versions together; avoid undocumented manual edits or hidden global state.

**Analogy:** A recipe with exact ingredients and steps can be repeated by someone else. Reproducible code works in the same way.

### Syntax

- `def transform(values):`: Define one reusable operation.
- `[x * x for x in values]`: Create a new transformed list.
- `return result`: Pass output to the next step.

### Worked example

```python
def squared(values):
    return [x*x for x in values]
print(squared([2,3]))
```


### Trace

- **Original:** [2, 3] — Input remains available.
- **Transform:** 2² = 4 · 3² = 9 — Apply a rule to each item.
- **New list:** [4, 9] — Return a separate result.
- **Original again:** [2, 3] — No unexpected mutation.

### Common mistakes

- Use values.sort() when returning a new list — This mutates the original. Use sorted or a comprehension.
- Depend on hidden global data — Pass inputs explicitly and record dependencies.

**Career application:** Engineers build repeatable pipelines; scientists reproduce experiments and feature transformations.

### Guided demonstration: Build a reusable function without changing the input

```python
def add_fee(amounts, fee):
    result = [amount + fee for amount in amounts]
    return result

raw = [10, 20, 30]
print(add_fee(raw, 2))
print(raw)
```

**Output**

```text
[12, 22, 32]
[10, 20, 30]
```

- Pass the original list and fee explicitly; do not depend on a hidden global variable.
- A list comprehension constructs a new list. The old values stay unchanged.
- Returning a new list makes the function easier to reuse in a pipeline. Document input types, Python version and example commands.

## Lab 34 — Technical documentation

A docstring is a string placed as the first statement inside a function, module or class. It explains purpose, parameters, return value and important assumptions. Comments explain why a particular instruction is used.

A README explains how to set up and run the project, what the input data means, what the outputs are and what limitations apply. Include dependencies and reproducible examples without private information.

Document edge cases and error behavior. For a ratio, a denominator of zero has no defined result; if the contract says return None, state that explicitly. Round the final ratio to two decimals.

**Analogy:** A good recipe explains the ingredients, quantities, steps and expected outcome. Documentation explains how to use code and what to expect.

### Syntax

- `def area(w, h):`: Name the function and parameters.
- `    """Return rectangle area."""`: A docstring at the start of the body.
- `return w * h`: Return the calculated result.
- `if denominator == 0:`: Handle the undefined case before division.

### Worked example

```python
def area(w,h):
    """Return rectangle area for numeric dimensions."""
    return w*h
```


### Trace

- **Contract:** area(w, h) → area — Explain input and output.
- **Example:** area(2, 3) — Choose reproducible inputs.
- **Output:** 6 — Show the expected result.
- **Documentation:** Purpose · inputs · outputs · limits — Make the code understandable to another learner.

### Common mistakes

- Put the docstring after return — Place it as the first function statement.
- Include credentials in the README — Never publish passwords, tokens or private participant data.

**Career application:** All data professionals document workflows so other people can verify and reproduce results.

### Guided demonstration: Document an operation and its edge cases

```python
def speed(distance, hours):
    """Return distance per hour, rounded to 2 decimals; None if hours is zero.

    distance and hours must be numeric, in kilometres and hours.
    """
    if hours == 0:
        return None
    return round(distance / hours, 2)

print(speed(10, 3))
print(speed(10, 0))
```

**Output**

```text
3.33
None
```

- Place the docstring as the first statement inside the function. It states purpose, units, types and the zero-denominator rule.
- Check zero before division. Return None for undefined speed rather than returning a misleading numeric value.
- Include reproducible examples and expected results in a README; never include secrets or real private participant records.

## Beginner primer

###### Before your first lab: how Python programs work

You do not need to know functions or dictionaries yet. We will introduce just enough to complete the first activity, and study them in more depth later.

###### 1. Input, processing and output

A program receives information, performs instructions and gives back a result. For example, the string `'12'` enters a conversion, and the integer `12` comes out.

###### 2. A function is a small reusable program



```
def add_one(number):
    result = number + 1
    return result

answer = add_one(4)
print(answer)
```


`def` introduces the function. The name `number` is a parameter, which receives 4 when called. A colon begins the body; four spaces mark the instructions belonging to the function. `return` sends 5 back to the caller. `print` displays it, but does not replace return.

###### 3. A dictionary groups named fields



```
book = {'title': 'Science', 'pages': 120}
print(book['pages'])
```


The curly braces create a dictionary. Each quoted key is a label; the colon connects that label to its value. Separate pairs with commas. The expression in square brackets retrieves the value for one key, here 120.

###### 4. Run and test

Run a small example in Demo. Predict the output, execute it and compare the result. When writing an independent function later, preserve the name and parameters in the starter code, replace `pass` with your instructions and return the value the contract requests. Check normal values, zero and other stated edge cases.

## Companion videos

### python

- [Python for Data Analytics — main guided course](https://www.youtube.com/watch?v=wUSDVGivd-8)
- [Python beginner tutorial](https://www.youtube.com/watch?v=b093aqAZiPU)

### numpy

- [NumPy tutorial](https://www.youtube.com/watch?v=zI5ducyfyNc)
- [Additional NumPy tutorial](https://www.youtube.com/watch?v=QUT1VHiLmmI)

### pandas

- [Pandas tutorial](https://www.youtube.com/watch?v=EXIgjIBu4EU)
- [Additional pandas resource](https://www.youtube.com/watch?v=2uvysYbKdjM)

### plot

- [Data visualization resource](https://www.youtube.com/watch?v=OZOOLe2imFo)
