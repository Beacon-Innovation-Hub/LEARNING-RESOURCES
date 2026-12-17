# Module 01 — Python Programming

> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.

[Course contents](../README.md)

### Setup and first program

<!-- lesson:v4-01-setup-and-first-program -->

#### Module 01 — Python fundamentals

##### 1.1 Setup and first program

Use a local Python 3 environment, Jupyter or the BIH browser environment. Verify your version and create an isolated environment:



```bash
python --version
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell (instead of the preceding command):
# .venv\Scripts\Activate.ps1
python -m pip install numpy pandas matplotlib jupyter openpyxl
jupyter notebook
```



Use `python3` where required. A virtual environment isolates project libraries. `print()` displays output:



```python
print("Hello, World!")
print("Server is running.")
print("Transaction completed.")
```

#### Interpreter and environment

The interpreter runs Python source; the environment contains installed packages and versions. An editor is not itself the runtime. The same code can behave differently if dependencies, file paths or inputs change.

Record Python and package versions and use a small reproducible command before troubleshooting a longer program.

```python
import sys
print(sys.version_info.major)
```

**Output**

```text
3
```

## Lab 01 learning notes — Variables and data types

<!-- unit:lab-01 -->

### Variables and types

<!-- lesson:v4-01-variables-and-types -->

##### 1.2 Variables and types

A variable is a name referring to a value or object. Use descriptive names. Assignment evaluates the right side before assigning the result.



```python
name = "Ayanda"       # str: text
projects = 2          # int: whole number
attendance = 80.5     # float: floating-point number
has_github = True     # bool: true or false
last_review = None    # NoneType: absence of a value
projects += 1
print(f"{name} completed {projects} projects.")  # 3 projects
print(type(attendance))  # <class 'float'>
```



A warehouse has 10 laptops and sells 3: `quantity = 10; quantity = quantity - 3` gives 7. `None` is not zero: a missing rainfall reading does not prove there was no rain.

###### Update inventory — static default state

Assignment changes the value referenced by a variable.

Inputs: Laptops sold: 3 (range 0–10)

Laptop  Laptop  Laptop  Laptop  Laptop  Laptop  Laptop

7
quantity = 10 − sold

###### Conversion



```python
print("100" * 3)       # 100100100
print(int("100") * 3)  # 300
print(float("12.5"))   # 12.5
print(int(7.9))        # 7 (truncates toward zero)
print(str(100))        # text '100'
```



Keep identifiers as strings when leading zeros matter. `int("unknown")` raises `ValueError`. `bool("False")` is True because non-empty strings are truthy; parse text explicitly instead.

###### Strings versus numbers — static default state

Observe repetition versus multiplication.

Inputs: Type: String (options: String, Integer); Value: 12 (range 1–25); Multiplier: 3 (range 1–6)

121212
"12" * 3

###### Variables, type choices and conversion in detail

Assignment is read from right to left: evaluate the expression, then bind the name to the result. Reassignment changes what a name refers to. Choose a type according to the meaning of the value, not its appearance.

**Worked example 1 — Inventory.** quantity = 12; quantity = quantity - 4. Python first computes 12 - 4, then stores 8 under quantity.

**Worked example 2 — Scientific reading.** temperature = 36.72 is a float; samples = 3 is an int. Multiplying or dividing them may return a float.

**Worked example 3 — Forms.** The text "0035" might be a product ID, so retain it as a string. If it is a count, int("0035") gives 35.

**Worked example 4 — Monitoring.** online = False is a Boolean. status = "False" is a non-empty string and bool(status) is True. They are not interchangeable.



```python
stock = 25
stock += 10
stock -= 8
print(stock)                 # 27
raw_temperature = "36.72"
print(float(raw_temperature) + 1)  # 37.72
print(bool("False"))        # True
print("False".lower() == "true")  # False
```



Interactive reinforcement is available in the BIH member workspace.

**Common mistake:** Do not use int() for a measured decimal unless truncation is intentional. int(7.9) is 7, not 8.

#### Convert only after checking the input

Text arriving from a form or file may look like a number without being a valid quantity. A conversion changes representation, not meaning. Check the expected syntax and then the allowed range. The text 'False' is nonempty, so bool('False') is True; explicit token mapping is necessary.

Store product identifiers as text and quantities as numbers. Reject invalid Boolean tokens instead of silently treating them as false.

```python
print(bool('False'))
print({'true': True, 'false': False}['false'])
```

**Output**

```text
True
False
```

## Lab 02 learning notes — Operators and calculations

<!-- unit:lab-02 -->

### Arithmetic and comparisons

<!-- lesson:v4-01-arithmetic-and-comparisons -->

##### 1.3 Arithmetic and comparisons



| Operator | Meaning | Example / result |
| --- | --- | --- |
| + | Addition | 10 + 3 = 13 |
| - | Subtraction | 10 - 3 = 7 |
| * | Multiplication | 10 * 3 = 30 |
| / | Division | 10 / 4 = 2.5 |
| // | Floor division | 10 // 4 = 2 |
| % | Remainder | 10 % 4 = 2 |
| ** | Power | 2 ** 3 = 8 |




```python
profit = 15000 - 11000       # 4000 rand
attendance = 17 / 20 * 100   # 85.0 percent
density = 45.0 / 15.0        # 3.0 g/cm³
power = 12 * 2.5             # 30.0 W
full_boxes = 53 // 6         # 8
remaining = 53 % 6           # 5
```



###### Floor division and remainder — static default state

Pack products into boxes.

Inputs: Products: 23 (range 1–36); Capacity: 5 (range 2–9)

5/5  5/5  5/5  5/5  3/5

4
Full boxes
3
Remaining products

Comparison operators are `==`, `!=`, `>`, `<`, `>=`, `<=`. `=` assigns; `==` compares. `75 >= 75` is True. `30 != 30` is False.

###### Arithmetic, precedence and comparisons in detail

Python evaluates powers before multiplication and division, then addition and subtraction. Parentheses make the intended calculation clear. Comparisons return True or False; equal-to is written with two equals signs.

**Worked example 1 — Retail.** Three R200 items with a R50 delivery fee cost 3 × 200 + 50 = R650. Applying a 10% discount only to items gives 600 × 0.9 + 50 = R590.

**Worked example 2 — Warehouse.** 29 items in boxes of 6 gives 29 // 6 = 4 full boxes and 29 % 6 = 5 remaining. To ship all items, a fifth box is needed.

**Worked example 3 — Science.** A 2 kg object at 3 m/s has kinetic energy 0.5 × 2 × 3² = 9 J. The exponent applies to speed.

**Worked example 4 — Threshold.** 75 >= 75 is True but 75 > 75 is False. The exact wording of a rule changes which records are selected.



```python
print(2 + 3 * 4)  # 14
print((2 + 3) * 4)  # 20
print(18 / 4, 18 // 4, 18 % 4)  # 4.5 4 2
print(75 >= 75, 75 > 75)  # True False
```



###### Order of operations — static default state

Compare grouping with and without parentheses.

Inputs: a: 2 (range 1–10); b: 3 (range 1–10); c: 4 (range 1–10)


| Expression | Intermediate calculation | Result |
| --- | --- | --- |
| 2 + 3 * 4 | 2 + 12 | 14 |
| (2 + 3) * 4 | 5 * 4 | 20 |



**Common mistake:** Do not calculate a percentage as attended / total + 100. Multiply by 100 instead. Guard against total = 0.

#### Exact monetary arithmetic

Binary floating-point numbers cannot represent every decimal fraction exactly. For financial totals, use integer cents or Decimal values created from strings. State the rounding point and method: rounding individual lines and rounding the final sum can give different results.

A 12.5% discount on 199 cents is 24.875 cents. Round explicitly according to the business rule; do not assume an integer conversion rounds to the nearest cent.

```python
from decimal import Decimal, ROUND_HALF_UP
x = Decimal('199') * Decimal('0.125')
print(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))
```

**Output**

```text
25
```

## Lab 03 learning notes — Conditional statements

<!-- unit:lab-03 -->

### Conditions and logical operators

<!-- lesson:v4-01-conditions-and-logical-operators -->

##### 1.4 Conditions and logical operators

A conditional statement selects a branch according to a condition. Python checks `if` and `elif` from top to bottom; the first true branch runs. `else` handles the remaining cases. Indentation defines the block.



```python
mark = 72
if mark >= 50:
    print("Pass")
else:
    print("Fail")
```




```python
cpu_usage = 92
if cpu_usage >= 90:
    print("Critical")
elif cpu_usage >= 75:
    print("Warning")
else:
    print("Normal")
```



These CPU thresholds are illustrative, not universal operating standards. Try 74, 75, 89 and 90 to learn boundary behaviour.

###### If / elif / else — server monitor — static default state

Illustrative CPU thresholds; try 74, 75, 89 and 90.

Inputs: CPU usage (%): 68 (range 0–100)


| Condition | Status |
| --- | --- |
| cpu >= 90 | Not selected |
| elif cpu >= 75 | Not selected |
| else | RUN → Normal |


Normal
Program output



```python
order = 750
if order >= 1000:
    discount = 0.15
elif order >= 500:
    discount = 0.10
else:
    discount = 0
print(order * (1 - discount))  # 675.0
```



`and` requires both Boolean conditions to be true, `or` requires at least one, and `not` reverses a Boolean.



```python
has_github = True
has_linkedin = False
print(has_github and has_linkedin)  # False
print(has_github or has_linkedin)   # True
print(not has_linkedin)            # True
```



A service may remain available if the primary **or** backup server is online. A fictional registration rule may require both GitHub and LinkedIn; this is not an official BIH classification rule.

###### Boolean logic — static default state

Compare and, or, not.

Inputs: A: True (options: True, False); B: False (options: False, True); Operator: and (options: and, or, not)

false
Boolean result

###### Trace a decision: if, elif, else and independent if statements

A condition is evaluated to a Boolean. An if/elif/else chain selects at most one branch. Separate if statements are separate decisions and can both run. Write boundaries in an order that does not hide more specific conditions.

**Worked example 1 — School.** For marks 49, 50 and 51 under a pass threshold of 50, the outputs are Fail, Pass and Pass. The inclusive comparison handles the boundary.

**Worked example 2 — Cloud.** At CPU 92%, both cpu >= 75 and cpu >= 90 are true. Checking the critical condition first yields Critical.

**Worked example 3 — Retail.** An order worth R1,200 qualifies for the 15% tier. An if/elif chain does not also apply the 10% tier.

**Worked example 4 — Data validation.** A record may have both a duplicate ID and invalid attendance. Use two independent if statements if you need to report both problems.



```python
cpu = 92
if cpu >= 75:
    print("Warning")
elif cpu >= 90:
    print("Critical")  # never reached for 92

if cpu >= 90:
    print("Critical")  # correct order
elif cpu >= 75:
    print("Warning")
else:
    print("Normal")
```



###### Compare correct and incorrect if/elif ordering — static default state

Try 74, 75, 89, 90 and 100. A true first branch prevents later checks.

Inputs: CPU (%): 92 (range 0–100); Condition order: Critical first (options: Critical first, Warning first)


| Condition | Branch | Trace |
| --- | --- | --- |
| cpu >= 90 | Critical | True — selected |
| cpu >= 75 | Warning | Skipped |


Critical
Selected branch

**Common mistake:** Checking cpu >= 75 before cpu >= 90 in the same chain makes the Critical branch unreachable for high values.

###### Combine conditions without changing their meaning

Use and when both requirements must hold, or when either is sufficient, and not when reversing a Boolean. Parentheses make combined rules easier to read.

**Worked example 1 — Registration.** attendance >= 75 and projects >= 2 requires both. A participant with 90% attendance and one project fails the combined rule.

**Worked example 2 — Resilience.** primary_online or backup_online is True if either service is online. This describes a simplified availability rule, not a complete resilience design.

**Worked example 3 — Data quality.** not 0 <= attendance <= 100 detects values outside an allowed range. A missing value must be handled separately before numeric comparison.



```python
team = "Research"
print(team == "Cloud" or team == "Networking")  # False
print(team in {"Cloud", "Networking"})  # False
```



**Common mistake:** Python expression `team == "Cloud" or "Networking"` is truthy for all teams because the second string is non-empty. Compare both sides explicitly.

#### Decision boundaries and independent failures

A threshold needs a defined inclusive or exclusive boundary. An if/elif chain stops at its first true condition; separate if statements can identify several failures. Order matters when rules overlap.

A participant can fail both attendance and submission requirements. Record both reasons if remediation needs them, rather than reporting only the first failure.

```python
reasons = []
if 70 < 75: reasons.append('attendance')
if 1 < 2: reasons.append('submissions')
print(reasons)
```

**Output**

```text
['attendance', 'submissions']
```

## Lab 04 learning notes — Loops and iterations

<!-- unit:lab-04 -->

### Loops and comprehensions

<!-- lesson:v4-01-loops-and-comprehensions -->

##### 1.6 Loops and comprehensions

A loop repeats operations. A `for` loop iterates over a collection. A `while` loop continues while a condition is true.



```python
sales = [100, 250, 150, 300]
total = 0
for sale in sales:
    total += sale
print(total)  # 800
```



###### Trace a for loop — static default state

Advance the iteration slider.

Inputs: Completed iterations: 0 (range 0–4)

100  250  150  300

0
Running total



```python
for mark in [45, 80, 67, 90, 35]:
    if mark >= 75:
        print(mark)  # 80, 90 on separate lines
attempt = 1
while attempt <= 3:
    print(attempt)
    attempt += 1
```



A comprehension builds a collection from an iterable. For example, converting temperatures or applying a discount:



```python
prices = [100, 200, 300]
discounted = [price * 0.90 for price in prices]
high_marks = [mark for mark in [45, 80, 67, 90] if mark >= 75]
```



###### Loops: trace accumulation, counting and filtering

A loop processes one item per iteration. Initialise an accumulator before the loop. For a sum, add the value; for a count, add one when the condition holds; for filtering, append matching values to a list.

**Worked example 1 — Sales.** [100, 250, 150] starts with total=0. After each iteration the running total is 100, 350, 500.

**Worked example 2 — Marks.** [45, 80, 67, 90] has two marks at least 75. Add one for 80 and one for 90, not the marks themselves.

**Worked example 3 — Sensor quality.** [10, -2, 12, -1] with a non-negative rule becomes [10, 12]. An empty input produces an empty output.

**Worked example 4 — Retry simulation.** A while loop with attempt=1 and attempt<=3 runs three times if attempt increases each time.



```python
marks = [45, 80, 67, 90]
count = 0
selected = []
for mark in marks:
    if mark >= 75:
        count += 1
        selected.append(mark)
print(count, selected)  # 2 [80, 90]
```



###### Trace counting versus summing — static default state

Move through the list and compare two accumulators.

Inputs: Iterations: 0 (range 0–5); Minimum score: 75 (range 0–100)


| Mark | Condition | Count | Sum of matching marks |
| --- | --- | --- | --- |



0
Count
0
Sum

**Common mistake:** Initialising total = 0 inside a for loop loses the previous total. In while loops, failing to update the condition can cause an infinite loop.

###### Comprehensions: transform and select

A list comprehension can transform every item or select only items satisfying a condition. First understand the equivalent loop. Use a regular loop when complex branching or error reporting makes the comprehension difficult to read.

**Worked example 1 — Pricing.** [p * 0.9 for p in [100,200]] produces [90.0,180.0].

**Worked example 2 — Temperature.** [c + 273.15 for c in [0,20]] converts Celsius to Kelvin.

**Worked example 3 — Missing data.** [x for x in [10,None,20] if x is not None] retains the two observed values.



```python
values = [1, 2, 3, 4]
result = []
for x in values:
    if x >= 2:
        result.append(x * 2)
print(result)  # [4, 6, 8]
print([x * 2 for x in values if x >= 2])
```



**Common mistake:** Do not compare None with a numerical threshold. Filter missing values first or guard with `x is not None and x > 10`.

#### Loop invariants and reconciliation

A loop invariant is a property that stays true after each iteration. For a running total, it should equal the sum of the accepted values processed so far. Track rejected records separately so a skipped row cannot disappear without explanation.

A transaction report must reconcile processed rows with accepted and rejected rows. Test the empty input as well as a final row that changes the result.

```python
accepted = [5, 7]
rejected = ['?']
print(len(accepted) + len(rejected), sum(accepted))
```

**Output**

```text
3 12
```

## Lab 05 learning notes — Lists, tuples and sets

<!-- unit:lab-05 -->

### Collections

<!-- lesson:v4-01-collections -->

##### 1.5 Collections

A list is an ordered, mutable collection. A tuple is an ordered collection whose element references cannot be reassigned. A set contains unique hashable elements and has no guaranteed positional order. A dictionary stores key-value pairs.



```python
marks = [75, 80, 90, 65, 85]
print(marks[0])       # 75: first element
print(marks[-1])      # 85: last element
print(marks[1:4])     # [80, 90, 65]: end excluded
marks.append(95)
marks.remove(65)
print(sum(marks) / len(marks))  # 85.0
```



###### List indexing — static default state

Python uses zero-based and negative indices.

Inputs: Index: 0 (range -5–4)

75  80  90  65  85

75
marks[0]

###### List slicing — static default state

The end is excluded.

Inputs: Start: 1 (range 0–5); End: 4 (range 0–5)

75  80  90  65  85

[80,90,65]
marks[1:4]



```python
coordinates = (-28.75, 31.90)   # tuple
skills = ["Python", "SQL", "Python", "Git"]
print(len(set(skills)))         # 3
participant = {"name": "Ayanda", "team": "Data Science", "projects_completed": 2}
participant["projects_completed"] += 1
participant["skills"] = ["Python", "SQL"]
print(participant.get("linkedin"))   # None
```



Sets help identify unique categories or unique IP addresses in logs. Dictionaries model JSON records, such as weather measurements or transactions. A list of dictionaries models multiple records:



```python
records = [{"name":"Ayanda","projects":2}, {"name":"Sam","projects":3}]
print(records[1]["name"])  # Sam
```



###### Lists: positions, slices and changes

A list preserves order and allows repeated values. Indexing retrieves one item; slicing returns a new list of selected items; append adds one item. Python starts at index 0.

**Worked example 1 — Measurements.** readings = [18, 21, 24, 20]. readings[2] is 24 and readings[-1] is 20.

**Worked example 2 — Orders.** orders = [101, 102, 103, 104]. orders[1:3] is [102, 103]; the ending index 3 is excluded.

**Worked example 3 — Warehouse.** stock = [5, 8, 3]. stock[1] = 10 changes the second value. stock.append(4) adds a fourth element.

**Worked example 4 — Monitoring.** latencies = [30, 30, 80]. Repeated readings are preserved; converting to a set would lose frequency information.



```python
readings = [18, 21, 24, 20]
print(readings[2], readings[-1])  # 24 20
print(readings[1:3])  # [21, 24]
readings.append(22)
readings[0] = 19
print(readings)  # [19, 21, 24, 20, 22]
```



**Common mistake:** A list with length 4 has valid positive indices 0 through 3, not 4. Accessing index 4 raises IndexError.

###### Tuples: fixed positions for related values

A tuple is ordered like a list, but you cannot replace its element references. Use tuples for a fixed grouping of values such as coordinates or dimensions. A tuple can still contain a mutable object.

**Worked example 1 — Geography.** A coordinate (-28.75, 31.90) contains latitude then longitude. Unpacking gives latitude, longitude = coordinate.

**Worked example 2 — Images.** A resolution (1920, 1080) records width and height in a known order.

**Worked example 3 — Database keys.** A pair (participant_id, project_id) can identify a membership, provided each combination is unique.



```python
coordinate = (-28.75, 31.90)
latitude, longitude = coordinate
print(latitude, longitude)
print(type((5,)))  # <class 'tuple'>
```



**Common mistake:** A single-item tuple needs a trailing comma: (5,) is a tuple, whereas (5) is an integer.

###### Sets: uniqueness, intersection and difference

A set keeps unique hashable values. It is useful when membership matters more than order. Intersection finds shared elements; union combines unique elements; difference finds elements in one set but not another.

**Worked example 1 — BIH.** ["Python", "SQL", "Python"] becomes a set with two distinct skills.

**Worked example 2 — Networking.** A log with IP labels A, B, A, C contains three unique sources but four requests. Do not use the unique count as a request count.

**Worked example 3 — Training.** Required skills {Python, SQL, Git}; completed {Python, Git}. Difference gives {SQL}, the outstanding skill.



```python
required = {"Python", "SQL", "Git"}
completed = {"Python", "Git"}
print(sorted(required & completed))  # ['Git', 'Python']
print(sorted(required - completed))  # ['SQL']
```



###### Explore set operations — static default state

Select a set operation on two example skill groups.

Inputs: Operation: Intersection (options: Intersection, Union, A minus B, B minus A)


| Set | Skills |
| --- | --- |
| A | Python, SQL, Git |
| B | Python, Linux, Git |


Python  Git

2
Unique elements in result

**Common mistake:** An empty dictionary is {}. Use set() to create an empty set. Set iteration does not guarantee a particular order.

#### Order, membership and multiplicity

A list keeps order and repeated values; a set supports membership and distinct values. A tuple is useful for a fixed group of fields and can be used as a dictionary key when its members are hashable. Converting to a set loses multiplicity and does not promise the original ordering.

When reconciling two enrolment lists, distinct identities answer a different question from attendance events. Preserve the original lists and report both if necessary.

```python
a = ['B','A','B']
print(list(dict.fromkeys(a)))
print(len(a), len(set(a)))
```

**Output**

```text
['B', 'A']
3 2
```

## Lab 06 learning notes — Dictionaries and nested data

<!-- unit:lab-06 -->

###### Dictionaries and Nested Data — Interactive Learning

We will use everyday objects to understand how data is organised before looking at Python syntax. Think about school lockers, smartphones, stationery shops, backpacks, refrigerators and shopping baskets.

###### 1. Understanding a dictionary using a school locker

Imagine a school locker that has different labelled compartments. Each compartment stores a particular object.

Static default state


![School locker with four labelled compartments; books selected](diagrams/dictionaries-nested-1.svg)



Python instruction

locker["books"]

---

Retrieved value

📘 Mathematics textbook

###### Interactive school locker

Select any compartment to retrieve its contents.

The label on each compartment is called a **key**, while the object stored inside the compartment is called a **value**.

Python represents this locker using a dictionary:



```
locker = {
    "books": "Mathematics textbook",
    "stationery": "Pencil",
    "food": "Sandwich",
    "drink": "Water bottle"
}
```



A dictionary is a collection of data organised into key-value pairs. Curly brackets enclose the dictionary, a colon separates each key from its value, and commas separate pairs. String keys are written in quotation marks. Keys are unique; assigning another value to an existing key replaces its value.

When we write:


```
print(locker["food"])
```



Python looks for the compartment labelled `"food"` and retrieves its contents.

Output:


```
Sandwich
```



We do not need to know the position of the compartment. We only need to know its label.

###### 2. Understanding keys, values and data types

Consider a smartphone. A smartphone has several properties that describe it, and each property can contain a different type of data.

Static default state


![Smartphone properties: brand string, storage integer, price float, wifi Boolean and colour string](diagrams/dictionaries-nested-2.svg)



One physical object represented by a dictionary containing different data types.



```
phone = {
    "brand": "Samsung",
    "storage": 128,
    "price": 5999.99,
    "wifi": True,
    "colour": "Black"
}
```



Notice that a dictionary does not require every value to have the same data type.



| Key | Value | Data type |
| --- | --- | --- |
| brand | Samsung | String |
| storage | 128 | Integer |
| price | 5999.99 | Float |
| wifi | True | Boolean |
| colour | Black | String |



This allows us to describe complicated real-world objects using a single data structure. A key can be a string, number or another hashable value, but beginners usually use strings. Values can also be lists or other dictionaries.

###### 3. Adding, updating and removing dictionary data

Imagine that you own a stationery shop. You need to keep track of how much stock is available. Instead of creating a new dictionary every time someone buys something, you can modify the existing dictionary.

Static default state


![Stationery shelves: Pens 20, Books 15, Pencils 30](diagrams/dictionaries-nested-3.svg)



Executed Python instruction

# Select an operation

---

Current dictionary

inventory = {
"Pens": 20,
"Books": 15,
"Pencils": 30
}

###### Interactive stationery shop

###### Adding a new item

When the shop starts selling rulers, we can add a new key-value pair.


```
inventory["Rulers"] = 10
```



###### Updating an existing item

If a customer buys five pens:


```
inventory["Pens"] = inventory["Pens"] - 5
```



Python retrieves the existing quantity, subtracts five and stores the new quantity under the same key.

###### Removing an item

If the shop stops selling books:


```
del inventory["Books"]
```



The key and its associated value are removed. Dictionaries are therefore described as **mutable**, meaning that their contents can be changed after creation.

###### 4. Introduction to nested data using a school backpack

A school backpack does not only contain individual objects. It can also contain other containers, such as a pencil case or lunchbox. Those smaller containers can have their own contents. That is the basic idea behind **nested data**.

Static default state


![Open backpack; pencil case selected](diagrams/dictionaries-nested-4.svg)



Path taken through the nested structure

Backpack › pencil case › pen

Python instruction

backpack["pencil_case"]["pen"]

---

Output

🖊️ Blue pen

###### Explore the contents of a backpack

Open a container inside the backpack, then select an object.

The backpack can be represented as a dictionary containing other dictionaries.



```
backpack = {
    "pencil_case": {
        "pen": "Blue pen",
        "pencil": "HB pencil",
        "eraser": "White eraser"
    },
    "lunchbox": {
        "food": "Sandwich",
        "fruit": "Apple",
        "drink": "Orange juice"
    }
}
```



The outer dictionary is called `backpack`. The value associated with `"pencil_case"` is not a single string. It is another dictionary containing three key-value pairs.

###### Why do we need nested data?

Imagine trying to represent an entire school using a dictionary that contains only individual values. A school has classrooms, each classroom contains learners, and each learner has subjects and marks. Nested data allows us to organise information according to these real-world relationships.

###### 5. Accessing nested dictionaries one level at a time

Suppose we want to retrieve the blue pen from the backpack. In real life, we first open the backpack, then open the pencil case, and finally retrieve the pen. Python follows the same process.

Static default state


![Start with the outer backpack dictionary. It contains two smaller dictionaries.](diagrams/dictionaries-nested-5.svg)



backpack

---

Start with the outer backpack dictionary. It contains two smaller dictionaries.

###### Nested access simulator



```
print(backpack["pencil_case"]["pen"])
```


Output:


```
Blue pen
```



Each pair of square brackets in this example takes us one level deeper into the data structure.

###### 6. Lists inside dictionaries using a refrigerator

A refrigerator contains different compartments. Each compartment can contain several items of the same category. For example, the fruit compartment can contain several different fruits. This is a useful way to understand a **list inside a dictionary**.

Static default state


![Refrigerator: fruits compartment, index 0 selected](diagrams/dictionaries-nested-6.svg)



Python instruction

fridge["fruits"][0]

---

Output

Apple

###### Interactive refrigerator



```
fridge = {
    "fruits": ["Apple", "Banana", "Orange"],
    "drinks": ["Milk", "Water", "Juice"],
    "vegetables": ["Carrot", "Broccoli", "Tomato"]
}
```



To retrieve the banana, we write:


```
print(fridge["fruits"][1])
```



The first square brackets use a dictionary key because `fridge` is a dictionary. The second square brackets use an index because the value stored under `"fruits"` is a list. Remember that Python list indexing begins at zero. Therefore, index `1` refers to the second item.

###### 7. Lists of dictionaries using a supermarket shopping basket

Imagine buying three products from a supermarket. Each product has a name, price and quantity. A single product can be represented by a dictionary. However, because we have several products, we can store all those dictionaries inside a list.

Static default state


![Shopping basket with Milk selected](diagrams/dictionaries-nested-7.svg)



Python instruction

basket[0]["price"]

---

Retrieved value

24.99

###### Supermarket basket simulator



```
basket = [
    {"name": "Milk", "price": 24.99, "quantity": 2},
    {"name": "Bread", "price": 18.50, "quantity": 1},
    {"name": "Eggs", "price": 39.99, "quantity": 2}
]
```



Notice that the outer structure uses square brackets because it is a list. Each individual product uses curly brackets because it is a dictionary. To get the price of the bread:


```
print(basket[1]["price"])
```


Output:


```
18.5
```



Python first retrieves the dictionary at index `1`. It then looks for the key `"price"` inside that dictionary.

###### 8. Applying nested data in real-world data analysis

A data analyst might be asked to calculate the total value of the shopping basket. Instead of manually calculating each product's cost, Python can move through the list of dictionaries using a loop.

Static default state

🥛
**Milk**
2 × R24.99

Unprocessed

🍞
**Bread**
1 × R18.50

Unprocessed

🥚
**Eggs**
2 × R39.99

Unprocessed

---

Running total

R0.00



![Progress 0 of 3](diagrams/dictionaries-nested-8.svg)



total = 0

###### Supermarket checkout simulation

Process each item to understand how Python loops through nested data.

The corresponding Python program is:


```
total = 0

for product in basket:
    item_total = product["price"] * product["quantity"]
    total = total + item_total

print(round(total, 2))
```


Output:


```
148.46
```



During each repetition of the loop, `product` represents one dictionary from the basket. Python retrieves the price and quantity, multiplies them and adds the result to the running total. This is exactly the type of operation performed by data analysts when processing sales, inventory and financial records.

###### 9. Understanding deeply nested data

We can extend the same principle to an entire school.

Static default state


![School hierarchy: grade 10 Ada and Lebo; grade 11 Sam and Thabo; each has maths and science marks](diagrams/dictionaries-nested-9.svg)



###### School data hierarchy

Each level contains more information about the level above it.



```
school = {
    "grade_10": [
        {"name": "Ada", "marks": {"maths": 85, "science": 90}},
        {"name": "Lebo", "marks": {"maths": 78, "science": 81}}
    ],
    "grade_11": [
        {"name": "Sam", "marks": {"maths": 92, "science": 88}},
        {"name": "Thabo", "marks": {"maths": 70, "science": 84}}
    ]
}
```



To retrieve Ada's mathematics mark:


```
school["grade_10"][0]["marks"]["maths"]
```



Python travels through four levels of information after starting with the school dictionary.

🏫
**School**
school

Dictionary

↓

🚪
**Grade 10**
["grade_10"]

List

↓

👤
**First learner**
[0]

Dictionary

↓

📋
**Marks**
["marks"]

Dictionary

↓

📐
**Mathematics mark**
["maths"]

Integer

---

**Retrieved value**   85

###### 10. Real-world applications and careers



| Career | Application of nested data |
| --- | --- |
| Data Analyst | Sales records and customer information |
| Data Scientist | Structured datasets and model configurations |
| Data Engineer | Processing JSON records and API responses |
| Software Developer | User profiles and application settings |
| Cloud Engineer | Infrastructure configuration files |
| Cybersecurity Analyst | Security events and system logs |



###### Useful dictionary methods and common mistakes

If a key does not exist, square brackets raise a `KeyError`. The `in` operator checks whether a key exists. Use `.get()` when a value may be missing: it returns `None` by default, or your chosen fallback.



```
print("brand" in phone)              # True
print(phone.get("model", "Unknown")) # Unknown

for key in phone:
    print(key)

for value in phone.values():
    print(value)

for key, value in phone.items():
    print(key, value)
```



Use square brackets, not round brackets, to access a value. When the next structure is a list, use a number; when it is a dictionary, use its key. Do not assume that `bool("false")` returns `False`: nonempty strings are truthy. To interpret text that is guaranteed to be true or false, compare `text.strip().lower() == "true"`.

#### Nested updates and accidental shared state

A dictionary can contain mutable lists and other dictionaries. Assigning a second variable to the same object does not copy it. A shallow copy creates a new outer dictionary but still shares the nested values. A deep copy recursively copies the nested objects.

A reporting routine should not alter its source records. Create a separate result or make an appropriate copy before updating a nested list.

```python
from copy import deepcopy
raw = {'scores': [60, 70]}
report = deepcopy(raw)
report['scores'].append(80)
print(raw['scores'], report['scores'])
```

**Output**

```text
[60, 70] [60, 70, 80]
```

### Original dictionary reference examples

###### Dictionaries: keys, values and nested records

A dictionary links each unique key to a value. Use a key to retrieve a value, not a numerical position. Dictionaries naturally represent a record with named fields; a list of dictionaries represents multiple records.

**Worked example 1 — Weather.** reading = {"temperature": 25.5, "humidity": 68}. reading["humidity"] retrieves 68.

**Worked example 2 — Retail.** product = {"id": "001", "stock": 5}. product["stock"] += 2 updates only the stock to 7.

**Worked example 3 — BIH.** records = [{"name":"Sam","projects":3}, {"name":"Nandi","projects":4}]. records[1]["projects"] selects the second record, then its project count.



```python
product = {"id": "001", "stock": 5}
product["stock"] += 2
print(product["stock"])  # 7
print(product.get("price"))  # None
for key, value in product.items():
    print(key, value)
```



###### Dictionary lookup and missing keys — static default state

Compare bracket lookup and get().

Inputs: Key: id (options: id, stock, price, name); Lookup: Brackets (options: Brackets, get())


| Key | Value |
| --- | --- |
| id | 001 |
| stock | 7 |
| name | Mouse |


"001"
Result

**Common mistake:** A missing key accessed with brackets raises KeyError. get() returns a default, but distinguish missing keys from fields explicitly set to None when it matters.

## Lab 07 learning notes — Functions and exception handling

<!-- unit:lab-07 -->

### Functions, modules and classes

<!-- lesson:v4-01-functions-modules-and-classes -->

##### 1.7 Functions, modules and classes

A function is a reusable block of code. Parameters receive inputs; `return` passes the result to the caller. `print()` only displays it.



```python
def calculate_total(price, quantity):
    return price * quantity

print(calculate_total(100, 3))  # 300
print(calculate_total(250, 5))  # 1250

def calculate_average(values):
    if not values:
        return None
    return sum(values) / len(values)

def calculate_attendance(attended, total):
    if total <= 0 or not 0 <= attended <= total:
        raise ValueError("Invalid attendance values")
    return attended / total * 100
```



###### Function input validation — static default state

Try zero sessions or impossible attendance.

Inputs: Attended: 17 (range 0–30); Total: 20 (range 0–30)

85%
Returned percentage

A module is a reusable Python file or library component. Import functions rather than rewriting them. For example, put `calculate_average` in `calculations.py`, then use `from calculations import calculate_average` in a separate file.



```python
import math
import statistics
print(math.sqrt(81))             # 9.0
print(statistics.mean([60,75,90])) # 75
```



A class defines the structure and behaviour of objects. Each participant object below has its own project count.



```python
class Participant:
    def __init__(self, name, team):
        self.name = name
        self.team = team
        self.projects = 0
    def complete_project(self):
        self.projects += 1

ayanda = Participant("Ayanda", "Data Science")
sam = Participant("Sam", "Networking")
ayanda.complete_project()
print(ayanda.projects, sam.projects)  # 1 0
```



###### Functions: inputs, processing, return and reuse

Define the function once, then call it with different arguments. A return value can be stored and used in later calculations. Parameters are local names; calling a function does not automatically change a similarly named variable outside it.

**Worked example 1 — Retail.** total(100,3) = 300. Call again with 250 and 2 to obtain 500; reuse the result to calculate a discount.

**Worked example 2 — Science.** density(45,15) returns 3. A volume of zero must be rejected before division.

**Worked example 3 — Data analysis.** average([10,20,30]) returns 20; average([]) should have a documented result, such as None.

**Worked example 4 — Monitoring.** A threshold function returns a status string. This allows another part of a system to decide whether to display or log the result.



```python
def density(mass, volume):
    if volume <= 0:
        raise ValueError("Volume must be positive")
    return mass / volume

result = density(45, 15)
print(result)  # 3.0
print(result * 2)  # 6.0
```



###### Trace a density function — static default state

Check inputs, compute output, then reuse the returned value.

Inputs: Mass (g): 45 (range 1–100); Volume (cm³): 15 (range 0–50)


| Step | Value |
| --- | --- |
| Inputs | 45 g, 15 cm³ |
| Return | 3 g/cm³ |
| Reuse: result × 2 | 6 g/cm³ |



**Common mistake:** A function that only prints a number returns None by default. Assigning its output to a variable will not capture the printed value.

###### Modules and classes: organising repeated work

Modules organise related code so that different scripts can reuse it. A class describes what objects know and can do. An instance is one individual object. self refers to that instance.

**Worked example 1 — Modules.** math.sqrt(81) calls a standard-library function. statistics.mean([10,20]) calls another. No need to reimplement either calculation.

**Worked example 2 — Products.** Two Product instances can maintain separate stock values. Updating one product should not change the other.

**Worked example 3 — Sensors.** A Sensor object can store its identifier and unit, then expose a method for converting or validating its readings.



```python
class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock
    def sell(self, count):
        if not 0 <= count <= self.stock:
            raise ValueError("Invalid sale")
        self.stock -= count

first = Product("Mouse", 10)
second = Product("Keyboard", 5)
first.sell(2)
print(first.stock, second.stock)  # 8 5
```



**Common mistake:** Do not store per-object mutable values as shared class attributes unless sharing is intentional. Initialise individual data inside **init**.

Browser Studio alternative — use in-memory data

Paste the corresponding complete example into Python Studio; it uses synthetic data rather than a downloaded file. Run code or use Preview plot where available. Local-file examples below are retained for real filesystem practice.



```python
import csv, io, json
import xml.etree.ElementTree as ET

records = list(csv.DictReader(io.StringIO("id,name,projects_completed\n101,Ayanda,3\n102,Sipho,5")))
print(records[0]["name"], int(records[0]["projects_completed"]))
obj = json.loads('{"name":"Ayanda","skills":["Python","SQL"]}')
print(obj["skills"])
root = ET.fromstring('<sensor><measurement unit="C">85.6</measurement></sensor>')
print(float(root.find("measurement").text))
```


Expected: Ayanda 3; ['Python', 'SQL']; 85.6. Only trusted synthetic XML is used.

###### Reading CSV, JSON and XML using Python's standard library

In Module 00 we studied how these formats organise information. Now we can use Python modules to read files. Save the fictional sample files in the same folder as your Python script: [participants.csv](../datasets/participants.csv), [participant.json](../datasets/participant.json) and [sensor.xml](../datasets/sensor.xml). These examples are local Python examples, not file uploads to the browser studio.

###### CSV: rows and fields



```python
import csv

with open("participants.csv", encoding="utf-8", newline="") as file:
    records = list(csv.DictReader(file))

print(records[0]["name"])
print(int(records[0]["projects_completed"]))
```




```
Ayanda
3
```



`import csv` loads the standard library module. `with open(...)` opens and automatically closes the file. `DictReader` uses header names as dictionary keys; `list` collects the records. CSV fields are initially text, so `int()` converts the project count. A proper parser handles quoted commas; do not simply split a CSV line at every comma.

###### JSON: objects and arrays



```python
import json

with open("participant.json", encoding="utf-8") as file:
    data = json.load(file)

print(data["name"])
print(data["skills"])
```




```
Ayanda
['Python', 'SQL', 'Pandas']
```



`json.load()` reads and decodes the JSON file. A JSON object becomes a Python dictionary; an array becomes a list. Access the name using its key and the skills using their key. The JSON Boolean values become `True` or `False`, and `null` becomes `None`.

###### XML: navigating a tree



```python
import xml.etree.ElementTree as ET

tree = ET.parse("sensor.xml")
root = tree.getroot()

print(root.find("location").text)
print(root.find("measurement").text)
```




```
Manufacturing Plant
85.6
```



`ET.parse()` parses the trusted example document; `getroot()` retrieves its root element. `find()` locates a child by tag name. `.text` extracts the text; use `float()` for numerical calculations. `root.find("measurement").get("unit")` obtains the unit attribute. Check that an element exists before accessing its text. For untrusted XML, use a hardened parser and enforce input-size limits; do not process arbitrary documents without security checks.

**Common mistake:** a filename extension does not guarantee valid contents. Missing files, malformed JSON/XML and invalid conversions require specific error handling, which we cover in the next lesson.

### Exceptions and validation

<!-- lesson:v4-01-exceptions-and-validation -->

##### 1.8 Exceptions and validation

An exception is an error detected during execution. Catch the specific exception you expect, and document invalid data rather than hiding errors.



```python
valid, invalid = [], []
for value in ["25", "30", "unknown", "15"]:
    try:
        valid.append(int(value))
    except ValueError:
        invalid.append(value)
print(valid)    # [25, 30, 15]
print(invalid)  # ['unknown']
```



###### Exceptions: distinguish the problem from the response

An exception stops the normal flow of a program. try contains an operation that may fail; except handles a named failure. A cleaning pipeline should keep evidence of rejected records instead of silently ignoring them.

**Worked example 1 — Conversion.** int("unknown") raises ValueError. Record the raw value and continue with other rows.

**Worked example 2 — Division.** 10 / 0 raises ZeroDivisionError. A denominator of zero should be validated before division.

**Worked example 3 — Dictionary.** record["missing"] raises KeyError. Decide whether the field is required or optional before using a default.

**Common mistake:** Avoid a bare except that catches unrelated failures. Handle expected errors specifically and let unexpected problems be investigated.

[Python tutorial](https://docs.python.org/3/tutorial/) · [Data structures](https://docs.python.org/3/tutorial/datastructures.html) · [Control flow](https://docs.python.org/3/tutorial/controlflow.html) · [Classes](https://docs.python.org/3/tutorial/classes.html) · [Exceptions](https://docs.python.org/3/tutorial/errors.html)

#### Specific errors and reusable validation

A function should separate conversion errors from business-rule failures. An input such as 'abc' cannot be converted to an integer; '-4' can be converted but may fail a rule requiring a non-negative quantity. Handle the expected exception close to the conversion rather than wrapping unrelated code in a broad exception handler.

Return an error reason with a failed value so that a caller can decide what to do. Avoid using zero as an error marker when zero is a genuine value. In the example, each result contains either a valid value or a specific failure.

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

**Output**

```text
(0, None)
(None, 'negative quantity')
(None, 'invalid integer')
```

## Lab 08 learning notes — Integrated programming challenge

<!-- unit:lab-08 -->

#### Combine small programming decisions into one solution

A complete program takes input, checks it, processes it and returns a useful result. You already know conditions, loops, functions and exceptions. Here the new skill is deciding how those pieces fit together, not learning their syntax again.

##### Plan the input and output

A warehouse sends a list of delivery durations. The manager needs the number of deliveries, their total duration and the number delivered within 30 minutes. Decide what an empty list should mean before writing code.

##### Separate responsibilities

A function should calculate the report. Input conversion belongs at the boundary if raw text is supplied; do not silently turn invalid text into zero. In this example the caller guarantees numeric durations.

##### Process once

Keep a running total and a count of on-time deliveries. Each loop iteration adds one duration and uses a condition to decide whether to increase the second counter.

##### Check the result

For 20, 35 and 30 minutes, the total is 85 and two deliveries are on time. The exact boundary of 30 counts. An empty list returns zeros, not an invented delivery.

**Worked example**

```python
def delivery_report(minutes):
    total = 0
    on_time = 0
    for duration in minutes:
        total += duration
        if duration <= 30:
            on_time += 1
    return {"deliveries": len(minutes), "total": total,
            "on_time": on_time}

print(delivery_report([20, 35, 30]))
```

**Output**

```text
{'deliveries': 3, 'total': 85, 'on_time': 2}
```

**Apply your understanding:** Plan a report for temperatures that counts readings and readings above a chosen threshold. Decide how to handle an empty list. Explain how adding a mean changes your plan.

#### Separate computation from presentation

A function that calculates a result can return structured data; another function can format that data for a person. Separating these responsibilities makes the calculation testable without reading printed text. Inject inputs rather than relying on hidden global values.

An eligibility report can return a status and reasons before a user interface chooses how to display them. Test the returned values independently of the wording of the screen.
