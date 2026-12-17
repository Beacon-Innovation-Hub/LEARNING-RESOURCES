

<!-- professional:df007 -->

## DF007 — Business intelligence and dashboards

## 1. Business intelligence

Business intelligence (BI) involves collecting, processing and presenting data to help organisations make informed decisions.

A dashboard is a visual interface that brings together important measurements and indicators.

A key performance indicator (KPI) is a measurable value used to evaluate progress towards a specific objective.

| Organisation | Example KPI |
|---|---|
| University | Graduation rate |
| Retail store | Monthly revenue |
| Hospital | Average patient waiting time |
| Online learning platform | Course completion rate |
| Software company | System availability |

## 2. Interactive simulation — BIH Business Dashboard



**BIH Learning Analytics — static default state**



Inputs: period: 6.

Registrations **1535**

Completions **1085**

Completion rate **70.7%**

Not yet completed **450**

###### Monthly performance



![Data chart](diagrams/dashboard-1.svg)


**Registrations  **Completions

Chart data



| Category | Registrations | Completions |
| --- | --- | --- |
| Jul | 120 | 72 |
| Aug | 165 | 105 |
| Sep | 210 | 140 |
| Oct | 280 | 182 |
| Nov | 340 | 250 |
| Dec | 420 | 336 |



Change the reporting period to see the indicators update.



## 3. Dashboard design principles

Dashboards must prioritise clarity, relevance, readability and accurate interpretation. Students will learn how to select appropriate visualisations, apply filters, create calculated metrics and design reports for different audiences.

| Visualisation | Suitable application |
|---|---|
| Bar chart | Comparing categories |
| Line chart | Examining trends over time |
| Histogram | Understanding distributions |
| Scatter plot | Investigating relationships |
| Box plot | Comparing distributions and identifying potential outliers |
| Heat map | Identifying patterns across two dimensions |
| KPI card | Displaying an important measurement |

## 4. Business intelligence tools

The course will introduce Microsoft Power BI, Tableau, Excel pivot tables, Apache Superset, Plotly and Python-based dashboard development.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF007-L01 | Calculate business KPIs using Python |
| DF007-L02 | Build an interactive analytical dashboard |
| DF007-L03 | Create a management performance report |

### Additional teaching and visual examples

## DF007 — Business intelligence

### Visual 19 — Retail business performance dashboard



**retail — static default state**



###### Retail Intelligence Centre

Illustrative monthly business data

Revenue **R480,000**

Operating expenses **R360,000**

Operating profit **R120,000**

Operating margin **25%**

###### Monthly revenue and expenses



![Data chart](diagrams/retail-2.svg)


**Revenue  **Expenses

Chart data



| Category | Revenue | Expenses |
| --- | --- | --- |
| Jul | 300000 | 260000 |
| Aug | 340000 | 290000 |
| Sep | 360000 | 310000 |
| Oct | 420000 | 330000 |
| Nov | 450000 | 350000 |
| Dec | 480000 | 360000 |



###### Revenue by product category



![Revenue by product category](diagrams/retail-3.svg)


**Food  **Beverages  **Electronics  **Household  **Other



| Category | Revenue |
| --- | --- |
| Food | R216 000 |
| Beverages | R120 000 |
| Electronics | R72 000 |
| Household | R48 000 |
| Other | R24 000 |



### Visual 20 — Customer conversion funnel



**funnel — static default state**



Website visitors · 10,000

Product views · 4,000

Added to cart · 1,200

Checkout started · 700

Purchases · 500





$$
\text{Conversion rate}=
\frac{500}{10000}\times100=5\%
$$



Learners can investigate where potential customers leave the purchasing process. The same technique can be applied to BIH registrations, online course enrolment and laboratory completion.

#### Metric contracts and dashboard verification

A dashboard metric must specify population, time window, dimensions, units and calculation. A filter changes the applicable denominator as well as the numerator. Ratios often need recomputation from totals rather than averaging displayed ratios.

A departmental pass rate should use the count of passed participants divided by the count eligible for that report. A no-data group is different from a zero-percent group. Reconcile the underlying table to each visual.

<!-- professional:df009 -->

## DF009 — Business reporting and data storytelling

## 1. What is data storytelling?

Data storytelling is the process of communicating insights through a combination of data, visualisations and explanations.

A good data professional must not only analyse information but also communicate what the results mean and what actions should be considered.



**storytelling — static default state**



![Data storytelling](diagrams/storytelling-4.svg)



## 2. The four types of analytics

| Type | Question answered | Example |
|---|---|---|
| Descriptive | What happened? | 400 students registered |
| Diagnostic | Why did it happen? | Investigate factors associated with increased registrations |
| Predictive | What might happen next? | Forecast future registrations |
| Prescriptive | What should we do? | Recommend resource allocation based on evidence |

## 3. Worked example — Educational performance

Suppose a learning platform records the following average assessment marks after introducing additional educational resources.



**marks trend — static default state**



![Data chart](diagrams/marks-trend-5.svg)


**Average assessment mark

Chart data



| Category | Average assessment mark |
| --- | --- |
| Jul | 58 |
| Aug | 62 |
| Sep | 67 |
| Oct | 71 |
| Nov | 75 |
| Dec | 82 |



### Calculating the improvement

Absolute change:



$$
82-58=24\text{ percentage points}
$$



Relative improvement:



$$
\frac{82-58}{58}\times100=41.38\%
$$



**Observation:** Average assessment marks increased over the six-month period.

**Interpretation:** The improvement coincided with the introduction of additional learning resources, although this alone does not prove that the resources caused the improvement.

**Recommendation:** Conduct a controlled evaluation to determine their effectiveness.

## 4. Interactive simulation — Misleading visualisations



**Same data. Different impression. — static default state**



Inputs: mode: honest.

![Data chart](diagrams/misleading-6.svg)


**Score

Chart data



| Category | Score |
| --- | --- |
| Team A | 75 |
| Team B | 82 |



The zero baseline preserves the proportional difference between the two bars.

Actual difference **7 percentage points**



Additional lessons will cover executive summaries, audience selection, report automation, accessible visualisations, avoiding misleading statistics, communicating uncertainty and responsible use of AI-generated insights.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF009-L01 | Identify and correct misleading visualisations |
| DF009-L02 | Produce an evidence-based business report |
| DF009-L03 | Present analytical findings to management |

### Additional teaching and visual examples

## DF009 — Data storytelling and communication

### Visual 23 — Correlation does not imply causation



**confounding scatter — static default state**



![Data chart](diagrams/confounding-scatter-7.svg)


**Swimming pool visitors

Chart data



| Category | Swimming pool visitors |
| --- | --- |
| 80 | 35 |
| 120 | 55 |
| 160 | 70 |
| 220 | 95 |
| 270 | 115 |
| 320 | 150 |
| 390 | 170 |



It may appear that buying ice cream causes people to visit swimming pools. However, there is another variable influencing both activities.



**confounding diagram — static default state**



![Confounding variable](diagrams/confounding-diagram-8.svg)



Hot weather is a possible common cause, also called a confounding variable in an appropriate causal analysis.

Students should learn how to distinguish evidence, assumptions, interpretations and conclusions.

### Visual 24 — Communicating forecasts responsibly



**forecast — static default state**



![Data chart](diagrams/forecast-9.svg)


**Actual demand  **Forecast demand  **Upper illustrative scenario  **Lower illustrative scenario

Chart data



| Category | Actual demand | Forecast demand | Upper illustrative scenario | Lower illustrative scenario |
| --- | --- | --- | --- | --- |
| Jul | 200 | — | — | — |
| Aug | 230 | — | — | — |
| Sep | 250 | — | — | — |
| Oct | 270 | — | — | — |
| Nov | 310 | — | — | — |
| Dec | 340 | 340 | 340 | 340 |
| Jan | — | 360 | 390 | 330 |
| Feb | — | 380 | 425 | 335 |
| Mar | — | 400 | 460 | 340 |



Instead of communicating that March demand **will be 400 units**, a responsible analyst explains that 400 is the central forecast and that other outcomes are possible.

The bounds in this example are illustrative planning scenarios, not statistically calculated prediction intervals. A later laboratory should teach learners how to estimate genuine prediction intervals and evaluate forecasting errors.

#### Evidence-led data storytelling

An analytical story starts with a question and a decision context, then presents the evidence, its uncertainty and its limits. Forecasts and historical observations must be labelled separately. Select comparisons that reflect the actual population rather than visually dramatic but unrepresentative examples.

A report can show that completion increased during a programme without claiming the programme caused it. Explain alternative influences and what further evidence would support a causal conclusion.
