# Module 00 — Introduction to Data

> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.

[Course contents](../README.md)

## Course guide

> Historical V2.2 source overview. Its original ten-module roadmap and nine supplementary labs are preserved for context; use the current 12-module navigation and official V3 progression above.

#### Common Data Foundations

**Beacon Innovation Hub (BIH) · Beginner to Intermediate**

Common prerequisite for Data Analyst, Data Scientist and Data Engineer. Learn a concept, study worked examples, predict a result, experiment, practise independently, complete the laboratory and submit evidence. All BIH participant records in these notes are fictional. Use only synthetic records for the competence assessment; never publish private participant data.

[Main guided course](https://youtu.be/wUSDVGivd-8) · [Python beginner tutorial](https://youtu.be/b093aqAZiPU) · [Original curriculum](https://github.com/Beacon-Innovation-Hub/LEARNING-RESOURCES/blob/main/DATA%20SCIENCE/Python%20For%20Data.md)

##### Course map

###### Learning roadmap — static default state

This checklist is saved for this browser session, not in the official BIH tracker.

Inputs:

00 — Understanding data

01 — Python fundamentals

02 — NumPy

03 — Pandas

04 — Data cleaning

05 — Multiple tables and joins

06 — Data visualisation

07 — EDA

08 — Validation

09 — Integrated assessment

0/10



| Module | Topic | Evidence |
| --- | --- | --- |
| 00 | Understanding data | Conceptual practice |
| 01 | Python fundamentals | Labs 01–02 |
| 02 | NumPy | Lab 03 |
| 03 | Pandas | Lab 04 |
| 04 | Data cleaning | Lab 05 |
| 05 | Multiple tables and joins | Lab 06 |
| 06 | Data visualisation | Lab 07 |
| 07 | Exploratory data analysis | Lab 08 |
| 08 | Validation and documentation | Lab 09 |
| 09 | Integrated foundation | Common Data Project |



For each reinforcement lesson, read the explanation, predict the worked output before running it, change one input, then complete the independent tasks without copying the worked answer. Revisit earlier concepts during every lab. The reveal panels are self-checks, not assessment evidence.

Watching videos is not evidence of competence. Complete practical work and technical defence. Junior classification additionally requires the relevant specialist foundation and applicable BIH assessment.

### Data and information

<!-- lesson:v4-00-data-and-information -->

#### Module 00 — Understanding data

##### 0.1 Data and information

**Data** is recorded facts, observations or measurements. **Information** is data organised or interpreted so that it has meaning. A decision uses information alongside context and judgement.

A supermarket records customer counts of 120, 150, 135, 180 and 215 from Monday to Friday. Total: 800. Average: 800 / 5 = 160. Friday is the busiest day in this small sample. A manager might investigate whether Friday needs more staff. Five days alone cannot establish a permanent pattern.

A hospital records temperatures, a factory measures component diameters, and a cloud engineer collects server response times. In each case, a measurement becomes useful when we understand what it represents and what question we want to answer.

###### From data to information — static default state

Change daily counts and compare total, average and busiest day.

Inputs: Mon: 120 (range 0–400); Tue: 150 (range 0–400); Wed: 135 (range 0–400); Thu: 180 (range 0–400); Fri: 215 (range 0–400)

Mon — 120

Tue — 150

Wed — 135

Thu — 180

Fri — 215

800
Total
160
Daily mean Busiest: Fri

###### From observations to a useful answer

A number without its context can be misleading. Ask what was recorded, in what unit, for which period, and what decision the result might support. A total describes the whole sample; an average describes the typical amount per observation.

**Worked example 1 — School.** Marks of 50, 70 and 90 total 210; divide by 3 to obtain an average of 70%. This does not mean every learner scored 70%.

**Worked example 2 — Retail.** A shop sells 10, 20 and 30 items over three days. Total = 60; average = 20 per day. The manager still needs the daily values to plan staffing.

**Worked example 3 — Cloud service.** Three requests take 20, 30 and 100 ms. Mean = 50 ms, but the 100 ms request may need investigation. One statistic cannot answer every question.

**Common mistake:** Do not compare totals from periods of different lengths without considering the exposure or number of observations.

#### From question to defensible evidence

Data describes recorded observations. Information arises when those observations are interpreted in context, such as a total with its unit and population. A metric is not a fact about everyone unless the data covers that population. A decision requires both evidence and the conditions under which it is reliable.

Twenty returned books out of one hundred loans is a return proportion for that collection period. It does not establish a return proportion for every library.

### Quantitative and qualitative data

<!-- lesson:v4-00-quantitative-and-qualitative-data -->

##### 0.2 Quantitative and qualitative data

**Quantitative data** represents numerical quantities that can be counted or measured. **Qualitative (categorical) data** represents qualities, names or groups. A variable may be encoded as a number without being a numerical quantity: a student ID is an identifier, not a measurement.

###### Discrete data

**Discrete data is quantitative data whose possible values are separate and countable.** Counts commonly use whole numbers: a warehouse can have 5 or 6 laptops, but not 5.5 laptops. Discrete values need not always be integers: a marking system that allows only half marks has separate values such as 5, 5.5 and 6.

###### Count warehouse products — static default state

A count changes in separate whole-number steps.

Inputs: Products: 5 (range 0–20)

📦 1  📦 2  📦 3  📦 4  📦 5

5
Whole products

###### Reinforce discrete data: counting, steps and limits

A discrete variable has separate possible values. Countable does not mean that the dataset is small: a network may record millions of requests, but the count still increases one request at a time.

**Worked example 1 — Stock.** A store has 8 phones and receives 3. Its count becomes 11, not 11.2.

**Worked example 2 — Security.** A login system records 0, 1, 2 or 3 failed attempts. The count cannot be 2.4, although a mean across many users can.

**Worked example 3 — Education.** If a test allows only half marks, possible values include 6, 6.5 and 7, but not 6.37. The spacing is 0.5.

**Worked example 4 — Scientific instruments.** A detector counts 103 pulses. The pulses are separate events, even if a rate of 10.3 pulses per second is calculated across ten seconds.

**Common mistake:** A decimal is not enough evidence of continuous data. Check which values are possible in the original variable.

###### Continuous data

**Continuous data is quantitative data that can, in principle, take any real value within an interval.** It is commonly obtained by measurement. A chemical sample can have a mass of 5 g, 5.1 g, 5.12 g or 5.123 g. An instrument rounds the reading to its available precision, but this does not change the underlying variable into a discrete quantity.

###### Measure temperature — static default state

The display rounds the underlying continuous measurement.

Inputs: Temperature °C: 36.72 (range 30–42); Decimal places: 2 (options: 0, 1, 2)

36.72 °C
Instrument display Underlying selected value: 36.72



| Context | Discrete variable | Continuous variable |
| --- | --- | --- |
| School | Number of learners: 31 | Time spent studying: 2.35 h |
| Hospital | Number of admissions: 12 | Body temperature: 36.72 °C |
| Manufacturing | Defective items: 3 | Diameter: 10.025 mm |
| Agriculture | Number of trees: 250 | Rainfall depth: 12.65 mm |
| Cloud computing | Running servers: 5 | Response time: 23.46 ms |
| Chemistry | Electron count: 8 | Mass: 4.237 g |
| Transport | Number of vehicles: 15 | Speed: 63.2 km/h |
| Sports | Goals scored: 2 | Running time: 10.32 s |
| Banking | Number of payments: 51 | Transaction processing duration: 0.85 s |
| BIH | Projects completed: 4 | Time spent on a project: 6.75 h |



The average of discrete counts can be fractional. Families with 2, 3 and 3 children have an average of 2.67 children, but an individual family still has a whole-number count. A recorded currency amount is usually discrete at the smallest currency unit, although analysts often model prices as continuous. Similarly, attendance calculated from a fixed number of sessions has discrete possible percentages, even when shown with decimals.

Use [NASA POWER](https://power.larc.nasa.gov/data-access-viewer/) to explore measured weather variables. Use the [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online-retail) to investigate product quantities; it contains historical UK retail transactions from 2010–2011. Inspect the metadata before analysis.

###### Reinforce continuous data: measurements and precision

A continuous quantity can vary by arbitrarily small amounts in the mathematical model. Instruments report a finite number of digits; the physical variable and the stored reading are not identical.

**Worked example 1 — Manufacturing.** A shaft may have a diameter of 10.012 mm. A ruler may display 10.0 mm, whereas a more precise instrument displays 10.012 mm. The underlying diameter is continuous.

**Worked example 2 — Chemistry.** A balance may report 2.35 g for a sample. Between 2.35 g and 2.36 g there are possible masses such as 2.354 g.

**Worked example 3 — Transport.** A runner finishes in 12.37 s. A stopwatch displaying 12 s rounds the duration; it does not turn time into a count.

**Worked example 4 — Weather.** Rainfall depth can be 2.3 mm, 2.31 mm or another value. Zero rainfall is a possible measurement, not necessarily missing data.

###### Same measurement, different precision — static default state

Change the mass and compare four display precisions.

Inputs: Mass in grams: 5.234 (range 5–6)


| Instrument precision | Recorded mass |
| --- | --- |
| 0 decimal places | 5 g |
| 1 decimal places | 5.2 g |
| 2 decimal places | 5.23 g |
| 3 decimal places | 5.234 g |


5.234
Selected underlying model value (g)

**Common mistake:** Do not decide the type only by looking at the recorded number. An integer temperature reading can represent a continuous quantity.

###### Nominal and ordinal data

**Nominal data** is categorical data without a natural order. Examples: blood group (A, B, AB, O), operating system (Linux, Windows, macOS), payment method (cash, card, EFT), department, product colour.

**Ordinal data** is categorical data with a meaningful order. Examples: satisfaction (poor, fair, good, excellent), incident severity (low, medium, high, critical), experience level (beginner, intermediate, advanced). The gaps between categories are not necessarily equal.

Other representations include Boolean (true/false), dates, timestamps, identifiers, free text and geographic coordinates. A Boolean is a two-category variable. A timestamp may be used to calculate numerical durations.

Interactive reinforcement is available in the BIH member workspace.

###### Reinforce categorical data and identifiers

Categories answer “which kind?” rather than “how much?”. Nominal categories have no natural order. Ordinal categories have an order, but gaps between levels are not necessarily equal. Identifiers label records.

**Worked example 1 — Retail.** Payment methods cash, card and EFT are nominal. Counting purchases by method is meaningful; averaging payment method codes is not.

**Worked example 2 — Support desk.** Severity levels Low, Medium, High and Critical are ordinal. A Critical incident ranks above High; we cannot assume it is exactly twice as severe.

**Worked example 3 — Banking.** An account reference such as 001234 is an identifier. Removing leading zeros may prevent correct matching.

**Worked example 4 — Education.** A satisfaction survey coded 1–5 is ordinal unless the analysis justifies treating its scale as numerical. The code 4 is not four times as satisfied as code 1.

**Common mistake:** Numerical codes do not automatically turn categories into measurements.

#### Measurement scales and numerical meaning

A number is not always a quantity. A student number identifies a person, while a mark measures performance. Nominal categories have no natural order. Ordinal categories have an order but the distance between categories is not necessarily equal. Interval measurements have meaningful differences but no meaningful absolute zero, as with Celsius temperature. Ratio measurements, such as mass, have meaningful differences and a true zero.

A temperature of 20°C is 10°C warmer than 10°C, but it is not twice as hot on that scale. A mass of 20 kg is twice 10 kg. Choosing the correct scale prevents meaningless calculations.

### Structure, sources and observations

<!-- lesson:v4-00-structure-sources-and-observations -->

##### 0.3 Structure, sources and observations

Structured data follows a defined schema, often rows and columns, such as a CSV or relational table. Semi-structured data uses keys or markers but may have flexible or nested fields (JSON, XML). Unstructured data does not naturally fit a predefined table (photos, audio, free text).



```json
{"name":"Ayanda","team":"Data Science","skills":["Python","SQL"]}
```



###### Common data formats: CSV, JSON and XML

A data format describes how information is represented in a file or message. CSV is typically tabular and structured; JSON and XML are often semi-structured because they support flexible or nested fields. All three can follow a defined schema. The format alone does not determine whether the data is structured.

Use the same fictional BIH participant records to compare the formats.



| ID | Name | Department | Projects completed |
| --- | --- | --- | --- |
| 101 | Ayanda | Data Science | 3 |
| 102 | Sipho | Data Engineering | 5 |
| 103 | Lerato | Networking | 2 |



###### 1. CSV — Comma-Separated Values

**Definition:** CSV is a plain-text data format that stores tabular data in rows and columns, typically using commas to separate individual values. Each record normally has a consistent arrangement of fields.

###### Example 1 — Participant records



```csv
id,name,department,projects_completed
101,Ayanda,Data Science,3
102,Sipho,Data Engineering,5
103,Lerato,Networking,2
```



The first row in this example is the **header**; each subsequent row represents one participant. The comma is the delimiter (separator). A CSV header is common but not compulsory.

###### Interactive CSV structure explorer

Select a record to see how its fields are separated.

Raw CSV record `101,Ayanda,Data Science,3`

↓

Separate values at the delimiters

↓

ID **101**

Name **Ayanda**

Department **Data Science**

Projects completed **3**

###### Example 2 — Supermarket transactions



```csv
product,quantity,unit_price
Bread,15,18.50
Milk,10,24.99
Sugar,8,32.50
```



A data analyst can calculate revenue, compare products and monitor stock requirements.

###### Example 3 — Scientific measurements



```csv
sample_id,temperature,mass
S01,25.6,12.45
S02,28.3,14.67
S03,26.1,11.82
```



A scientist could calculate averages, investigate relationships and identify unusual measurements.

**Important considerations:** CSV is lightweight; values are text until interpreted by software. Fields containing commas, quotes or line breaks need correct quoting, for example `101,"Ayanda, A."`. Splitting every line at each comma is not a reliable general CSV parser. CSV has no native nested data structure.

###### 2. JSON — JavaScript Object Notation

**Definition:** JSON is a lightweight text-based format that represents information using objects, key-value pairs, arrays and supported primitive values. JSON is often used for semi-structured data because fields and nesting can vary.

###### Example 1 — Participant records



```json
[
  {
    "id": 101,
    "name": "Ayanda",
    "department": "Data Science",
    "projects_completed": 3
  },
  {
    "id": 102,
    "name": "Sipho",
    "department": "Data Engineering",
    "projects_completed": 5
  },
  {
    "id": 103,
    "name": "Lerato",
    "department": "Networking",
    "projects_completed": 2
  }
]
```



Unlike CSV, JSON associates each value directly with a descriptive key.



![JSON department key and Data Science value, separated by a colon](diagrams/v4-00-structure-sources-and-observations-1.svg)


Understanding a JSON key-value pair.

###### Example 2 — Nested information



```json
{
  "name": "Ayanda",
  "department": "Data Science",
  "skills": ["Python", "SQL", "Pandas"],
  "projects": [
    {"name": "Retail Analysis", "status": "Completed"},
    {"name": "Weather Prediction", "status": "Active"}
  ]
}
```



Nested data is information contained inside another data structure. An object may contain arrays, and an array may contain objects.

###### Interactive JSON tree explorer

Expand the objects and arrays to explore nested information.

{ }  participant  Object

name:  "Ayanda"

department:  "Data Science"

skills  Array [3]

0:  "Python"

1:  "SQL"

2:  "Pandas"

projects  Array [2]

0: Retail Analysis — Completed  Object

name:  "Retail Analysis"

status:  "Completed"

1: Weather Prediction — Active  Object

name:  "Weather Prediction"

status:  "Active"

###### Example 3 — Weather API response



```json
{
  "location": "Durban",
  "temperature": 28.5,
  "humidity": 76,
  "wind_speed": 12.4,
  "raining": false
}
```



A weather application may receive this JSON from a server and display temperature, humidity and wind speed. JSON supports strings, numbers, Booleans, null, objects and arrays. Object keys are strings; JSON uses double quotes and lowercase `true`, `false` and `null`.

###### 3. XML — Extensible Markup Language

**Definition:** XML is a text-based markup language used to store, organise and transport data using descriptive tags and hierarchical structures. It is often semi-structured, but it can also follow a strict schema.

###### Example 1 — Participant records



```xml
<participants>
    <participant>
        <id>101</id>
        <name>Ayanda</name>
        <department>Data Science</department>
        <projects_completed>3</projects_completed>
    </participant>
    <participant>
        <id>102</id>
        <name>Sipho</name>
        <department>Data Engineering</department>
        <projects_completed>5</projects_completed>
    </participant>
    <participant>
        <id>103</id>
        <name>Lerato</name>
        <department>Networking</department>
        <projects_completed>2</projects_completed>
    </participant>
</participants>
```



Opening and closing tags describe the information contained within an element.



![XML name element consisting of an opening name tag, Ayanda content and a closing name tag](diagrams/v4-00-structure-sources-and-observations-2.svg)


Opening tag + content + closing tag form an element.

###### Example 2 — University student records



```xml
<student id="202601">
    <name>Ayanda</name>
    <degree>BSc Computer Science</degree>
    <modules>
        <module>Programming</module>
        <module>Statistics</module>
    </modules>
</student>
```



`id="202601"` is an **attribute** of the student element. The child elements describe the student and their modules.

###### Example 3 — Industrial sensor measurements



```xml
<sensor id="TEMP01">
    <location>Manufacturing Plant</location>
    <measurement unit="Celsius">85.6</measurement>
    <status>Warning</status>
</sensor>
```



An industrial monitoring system can exchange readings between software systems. The measurement's unit is an attribute; its value is element content.



![Sensor root with location, measurement and status child elements containing Manufacturing Plant, 85.6 and Warning](diagrams/v4-00-structure-sources-and-observations-3.svg)


XML hierarchy: the sensor has an id attribute and three child elements; measurement also has a unit attribute.

**Important considerations:** XML supports nested elements and attributes. Tag names are case-sensitive, elements must nest correctly and a document has one root element. XML is generally verbose and can be validated against schemas. Text values need interpretation as numbers or dates when required.

###### 4. Comparing CSV, JSON and XML

###### Interactive data format converter

Explore the same participant's name, identifier and three skills in each format. This is a fixed teaching example, not a general-purpose file converter.



```
id,name,skills
101,Ayanda,"Python;SQL;Pandas"
```


CSV stores the skills in a single text field using semicolons. Additional parsing is required.



```
{
  "id": 101,
  "name": "Ayanda",
  "skills": ["Python", "SQL", "Pandas"]
}
```


JSON naturally represents the skills as an array containing three separate values.



```
<participant>
  <id>101</id>
  <name>Ayanda</name>
  <skills>
    <skill>Python</skill>
    <skill>SQL</skill>
    <skill>Pandas</skill>
  </skills>
</participant>
```


XML represents each skill as a child element inside the skills parent element.

Characters in this example: **0**



| Characteristic | CSV | JSON | XML |
| --- | --- | --- | --- |
| Typical classification | Structured | Semi-structured | Semi-structured |
| Organisation | Rows and columns | Objects and arrays | Elements and attributes |
| Nested data | Not native | Supported | Supported |
| Data types | Text fields | Native basic types | Text, optionally schema-typed |
| Typical verbosity | Low | Moderate | High |
| Common application | Tabular datasets | APIs and web applications | Enterprise integration |
| File extension | .csv | .json | .xml |



###### 5. Real-world data processing

Imagine an online retailer with physical stores, a website and an external supplier system.



![Physical stores provide CSV sales, website API provides JSON customer orders, supplier system provides XML product records. Python processing produces a unified dataset for analysis and decision making.](diagrams/v4-00-structure-sources-and-observations-4.svg)


A data engineer extracts, validates and combines records; an analyst investigates sales; a data scientist can use the prepared dataset for demand modelling.

**Next:** In Module 01 we learn how Python reads these formats. NumPy handles numerical fields, Pandas loads and transforms tables, Matplotlib visualises the prepared data and EDA interprets it. The practical reading code is deliberately introduced later.

Sources include surveys, sensors, transaction systems, APIs, databases, logs and experiments. [Statistics South Africa](https://www.statssa.gov.za/) publishes official statistics; consult definitions and survey methodology before comparing populations.



| ID | Name | Team | Projects | Attendance (%) |
| --- | --- | --- | --- | --- |
| 1 | Ayanda | Data Science | 2 | 80.5 |
| 2 | Lerato | Networking | 1 | 65.0 |
| 3 | Sam | Data Science | 3 | 90.2 |



A **row** is an observation; a **column** is a variable; a **cell** is an individual value. The **grain** describes what one row represents. A hospital row might represent a patient, visit or laboratory test: these are different grains.

#### Grain, provenance and metadata

The grain describes exactly what one record represents. One row in a receipt-line table is one purchased item, not one customer or receipt. A variable is one characteristic recorded about that observation. Metadata describes the source, collection date, units, meaning and expected format of the variables.

If three receipts contain ten product lines, there are ten line observations and three receipt observations. Counting rows answers a different question from counting unique receipt IDs. Before analysing a source, record its grain and whether it came from direct measurement, an existing system or a secondary report.
