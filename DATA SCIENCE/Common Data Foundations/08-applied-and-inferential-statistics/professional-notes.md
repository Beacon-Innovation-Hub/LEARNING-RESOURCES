

<!-- professional:df005 -->

## DF005 — Inferential statistics

## 1. Descriptive versus inferential statistics

Descriptive statistics summarises the data that has already been collected.

Inferential statistics uses sample data to draw conclusions about a larger population while accounting for uncertainty.



**population — static default state**



![Population and sample](diagrams/population-1.svg)


A sample is selected from a population to estimate its characteristics.



For example, instead of asking every student at a university about internet accessibility, a researcher may select a representative sample of 400 students.

## 2. Statistical concepts

| Concept | Description |
|---|---|
| Population | Entire group being investigated |
| Sample | Subset of the population |
| Parameter | Numerical characteristic of a population |
| Statistic | Numerical characteristic calculated from a sample |
| Standard error | Measures sampling variability of an estimator |
| Confidence interval | An interval estimated using a method with a stated long-run coverage rate |
| Hypothesis testing | Evaluates evidence against a statistical claim |

### Standard error of the mean



$$
SE=\frac{\sigma}{\sqrt{n}}
$$



Where:

- $\sigma$ is the population standard deviation.
- $n$ is the sample size.

When the population standard deviation is known, an approximate 95% confidence interval for the mean is:



$$
\bar{x}\pm1.96\frac{\sigma}{\sqrt{n}}
$$



## 3. Interactive simulation — Sample size and uncertainty



**University examination research — static default state**



Inputs: n: 25; sd: 15.

Sample mean **70%**

Sample size **25**



![95% confidence interval](diagrams/confidence-2.svg)



Confidence interval **64.12–75.88%**

Margin of error **±5.88**

Increase the sample size to observe how sampling uncertainty decreases, assuming independent observations and a known population standard deviation.



## 4. Hypothesis testing

Suppose BIH introduces interactive simulations and wants to investigate whether they improve assessment performance.

The research hypotheses could be:



$$
H_0:\mu_{\text{new}}=\mu_{\text{old}}
$$





$$
H_1:\mu_{\text{new}}\ne\mu_{\text{old}}
$$



Students will be introduced to significance levels, p-values, Type I and Type II errors, t-tests, chi-square tests, ANOVA, correlation and regression.

~~~python
from scipy.stats import ttest_ind

traditional = [65, 70, 58, 72, 68]
interactive = [78, 82, 75, 86, 80]

statistic, p_value = ttest_ind(
    traditional,
    interactive,
    equal_var=False
)

print("Test statistic:", statistic)
print("P-value:", p_value)
~~~

The students must also evaluate whether the experimental design supports the conclusion, instead of relying solely on the p-value.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF005-L01 | Sampling and confidence intervals |
| DF005-L02 | Hypothesis testing using SciPy |
| DF005-L03 | Correlation, regression and interpretation |

### Additional teaching and visual examples

## DF005 — Applied and inferential statistics

This should receive the largest expansion because statistics is central to all three data specialisations. I would develop it as a complete introductory applied statistics component, rather than a brief overview.

## 5.1 Understanding distributions

A distribution describes how the values in a dataset are spread.

Different real-world phenomena produce different distributions.



**distributions — static default state**



###### Normal distribution



![Normal distribution](diagrams/distributions-3.svg)


Approximate distribution of adult heights within a comparable population.

###### Positively skewed distribution



![Positively skewed distribution](diagrams/distributions-4.svg)


Household income, property prices and customer waiting times often have long right-hand tails.

###### Negatively skewed distribution



![Negatively skewed distribution](diagrams/distributions-5.svg)


Marks from a relatively easy examination may cluster near the maximum.

###### Bimodal distribution



![Bimodal distribution](diagrams/distributions-6.svg)


Traffic volumes may peak during morning and evening commuting periods.

###### Uniform distribution



![Uniform distribution](diagrams/distributions-7.svg)


The outcomes of a fair random number generator are equally likely.



### Real-life applications

| Field | Variable studied | Possible distribution |
|---|---|---|
| Chemistry | Repeated instrumental measurements | Approximately normal |
| Economics | Household income | Right-skewed |
| Education | Marks in an easy examination | Left-skewed |
| Transport | Traffic volume across a day | Bimodal |
| Computing | Fairly generated random numbers | Uniform |

Students must learn to inspect real observations rather than assume that every dataset follows a normal distribution.

## 5.2 Histograms and frequency distributions

A histogram displays the frequency of numerical observations within intervals.

Suppose a manufacturing company measures the mass of 100 products.



**histogram — static default state**



![Data chart](diagrams/histogram-8.svg)


**Number of products

Chart data



| Category | Number of products |
| --- | --- |
| 90–94 | 3 |
| 94–98 | 19 |
| 98–102 | 54 |
| 102–106 | 19 |
| 106–110 | 5 |



Illustrative grouped frequency distribution. Mass measured in grams; interval upper boundaries are excluded except for the final interval.



The original individual measurements are unavailable. However, we can approximate the mean using the midpoint of each interval.

| Mass interval (g) | Midpoint | Frequency |
|---|---:|---:|
| 90–94 | 92 | 3 |
| 94–98 | 96 | 19 |
| 98–102 | 100 | 54 |
| 102–106 | 104 | 19 |
| 106–110 | 108 | 5 |



$$
\bar{x}\approx\frac{\sum f_ix_i}{\sum f_i}
$$





$$
\bar{x}\approx\frac{10016}{100}
$$





$$
\boxed{\bar{x}\approx100.16\text{ g}}
$$



This is an approximation because we have used class midpoints instead of the original measurements.

**Real-life use:** quality control in manufacturing, pharmaceutical production, food packaging and analytical chemistry.

## 5.3 Understanding variance and standard deviation

Two datasets may have the same mean but very different levels of variability.



**variance — static default state**



###### Machine A — Consistent production



![Machine A — Consistent production](diagrams/variance-9.svg)


Mean: 100 g · Population SD: 1.41 g

###### Machine B — Variable production



![Machine B — Variable production](diagrams/variance-10.svg)


Mean: 100 g · Population SD: 14.14 g



Both machines produce an average mass of 100 g, but Machine A is much more consistent.

For a complete population of measurements:



$$
\sigma=\sqrt{\frac{\sum(x_i-\mu)^2}{N}}
$$



For a sample used to estimate population variance:



$$
s=\sqrt{\frac{\sum(x_i-\bar{x})^2}{n-1}}
$$



The distinction between accuracy and precision should also be taught visually.



**precision — static default state**



![Accurate and precise](diagrams/precision-11.svg)

**Accurate and precise**



![Precise, not accurate](diagrams/precision-12.svg)

**Precise, not accurate**



![Accurate on average, imprecise](diagrams/precision-13.svg)

**Accurate on average, imprecise**



![Neither accurate nor precise](diagrams/precision-14.svg)

**Neither accurate nor precise**



This is especially important for chemistry, laboratory instrumentation, engineering and sensor calibration.

## 5.4 Normal distributions and the empirical rule

The normal distribution is a continuous probability distribution that is symmetric around its mean.

Its probability density function is:



$$
f(x)=\frac{1}{\sigma\sqrt{2\pi}}
e^{-\frac{(x-\mu)^2}{2\sigma^2}}
$$



### Visual 10 — Interactive normal distribution laboratory



**BIH Normal Distribution Studio — static default state**



Inputs: mean: 60; sd: 10; k: 1.

![Probability distribution](diagrams/normal-15.svg)



Approximate probability **68.27%**

Selected interval **50 to 70**

Adjust the mean and standard deviation. The shaded interval is measured in standard deviations from the mean.



### Real-life application — Manufacturing tolerances

Suppose a bottling machine produces bottles with an average volume of 500 mL and a standard deviation of 5 mL, following an approximately normal distribution.

| Interval | Approximate proportion |
|---|---:|
| 495–505 mL | 68.27% |
| 490–510 mL | 95.45% |
| 485–515 mL | 99.73% |

For 10,000 bottles:



$$
10000(0.9545)=9545
$$



Approximately 9,545 bottles are expected to contain between 490 mL and 510 mL.

Approximately 455 bottles would fall outside this interval.

This allows a manufacturer to estimate the number of products that may fail a specified tolerance.

## 5.5 Z-scores and standardisation

A Z-score describes how far an observation lies from the mean, measured in standard deviations.



$$
z=\frac{x-\mu}{\sigma}
$$



### Visual 11 — Comparing learners fairly



**Standardisation simulator — static default state**



Inputs: mark: 80; mean: 65; sd: 10.

![Probability distribution](diagrams/zscore-16.svg)



Calculated Z-score **1.50**

1.50 standard deviations above the mean.



Consider two learners:

| Learner | Mark | Class mean | SD | Z-score |
|---|---:|---:|---:|---:|
| A | 80% | 65% | 10 | 1.50 |
| B | 85% | 80% | 5 | 1.00 |

Learner A scored lower in absolute marks but performed better relative to the variability and mean of their own class.

**Other applications:** financial risk assessment, anomaly detection, scientific measurement comparisons and feature standardisation for machine learning.

## 5.6 Box plots and outlier detection

A box plot represents the median, quartiles and spread of a dataset.



**boxplot — static default state**



![Box plot](diagrams/boxplot-17.svg)



The interquartile range is:



$$
IQR=Q_3-Q_1
$$





$$
IQR=80-60=20
$$



A common rule for identifying potential outliers uses:



$$
\text{Lower fence}=Q_1-1.5(IQR)=30
$$





$$
\text{Upper fence}=Q_3+1.5(IQR)=110
$$



A mark of 10% is therefore a potential outlier in this example.

An outlier is not necessarily incorrect. It may represent a genuine observation that requires investigation.

## 5.7 Sampling and the central limit theorem

The central limit theorem explains why sample means often become approximately normally distributed as sample size increases, under suitable conditions, even when the underlying population is not normally distributed.



**clt — static default state**



###### Original population — customer waiting times



![Teaching diagram](diagrams/clt-18.svg)



###### Sampling distribution of mean — small samples



![Teaching diagram](diagrams/clt-19.svg)



###### Sampling distribution of mean — larger samples



![Teaching diagram](diagrams/clt-20.svg)


Conceptual illustration: sample means become more concentrated and often more normally shaped as sample size increases.



### Visual 12 — Interactive sample-size approximation



**Population mean: 50 minutes · Population SD: 12 minutes — static default state**



Inputs: n: 16.

![Probability distribution](diagrams/sample-size-21.svg)


n = 4 (amber) · n = 16 (blue)

Standard error **3.00 min**

95% margin of error **±5.88**

The curves use a normal population model. For other populations, the normal approximation depends on the sampling conditions and sample size.



### Why this matters in industry

A large hospital wants to estimate the average waiting time for patients. Increasing the number of independently sampled patients reduces uncertainty about the mean.

| Sample size | Standard error |
|---:|---:|
| 4 | 6.00 min |
| 16 | 3.00 min |
| 36 | 2.00 min |
| 64 | 1.50 min |
| 100 | 1.20 min |
| 400 | 0.60 min |

Notice that quadrupling the sample size halves the standard error.

## 5.8 Confidence intervals and survey approximations

Suppose an organisation surveys 500 students and discovers that 40 do not have reliable internet access.

The estimated population proportion is:



$$
\hat p=\frac{40}{500}=0.08
$$



An approximate 95% confidence interval is:



$$
\hat p\pm1.96\sqrt{\frac{\hat p(1-\hat p)}{n}}
$$





$$
0.08\pm0.0238
$$





$$
\boxed{5.62\%\text{ to }10.38\%}
$$





**survey — static default state**



###### Estimated proportion without reliable internet



![95% confidence interval](diagrams/survey-22.svg)



Lower bound **5.62%**

Estimate **8%**

Upper bound **10.38%**

Approximate interval assuming a suitable random sampling design. Alternative intervals, such as Wilson's, will also be introduced.



If the university has 20,000 students, an approximate planning estimate would be:



$$
20000(0.08)=1600
$$



An estimated 1,600 students may need internet support. The corresponding interval is approximately 1,124 to 2,076 students.

This is how statistics can assist universities with resource allocation rather than relying on assumptions.

## 5.9 Probability distributions and approximations

Probability distributions allow analysts to model uncertain events and estimate how frequently they may occur.

### Binomial distribution

The binomial distribution models the number of successes in a fixed number of independent trials with the same success probability.



$$
P(X=k)=\binom nkp^k(1-p)^{n-k}
$$



### Visual 13 — Interactive manufacturing defect simulator



**Manufacturing quality inspection — static default state**



Inputs: n: 20; p: 10.

![Data chart](diagrams/binomial-23.svg)


**Probability

Chart data



| Category | Probability |
| --- | --- |
| 0 | 12.15767 |
| 1 | 27.01703 |
| 2 | 28.51798 |
| 3 | 19.01199 |
| 4 | 8.97788 |
| 5 | 3.19214 |
| 6 | 0.8867 |
| 7 | 0.19705 |
| 8 | 0.03558 |
| 9 | 0.00527 |
| 10 | 0.00064 |
| 11 | 0.00007 |
| 12 | 0.00001 |
| 13 | 0 |
| 14 | 0 |
| 15 | 0 |
| 16 | 0 |
| 17 | 0 |
| 18 | 0 |
| 19 | 0 |
| 20 | 0 |



Expected defects **2.00**

Probability of zero defects **12.16%**



### Poisson approximation to the binomial distribution

When there are many independent trials and each event has a small probability, the binomial distribution can often be approximated using a Poisson distribution.



$$
\lambda=np
$$





$$
P(X=k)\approx\frac{e^{-\lambda}\lambda^k}{k!}
$$



Suppose a factory produces 1,000 electronic components and the probability of a defective component is 0.002.



$$
\lambda=1000(0.002)=2
$$



The probability of producing no defective components can be estimated as:



$$
P(X=0)\approx e^{-2}=0.13534
$$



The exact binomial probability is:



$$
P(X=0)=(0.998)^{1000}\approx0.13506
$$



| Method | Probability |
|---|---:|
| Exact binomial | 13.506% |
| Poisson approximation | 13.534% |
| Absolute difference | 0.028 percentage points |



**poisson — static default state**



![Data chart](diagrams/poisson-24.svg)


**Exact binomial  **Poisson approximation

Chart data



| Category | Exact binomial | Poisson approximation |
| --- | --- | --- |
| 0 | 13.506 | 13.534 |
| 1 | 27.067 | 27.067 |
| 2 | 27.094 | 27.067 |
| 3 | 18.063 | 18.045 |
| 4 | 9.022 | 9.022 |
| 5 | 3.602 | 3.609 |
| 6 | 1.197 | 1.203 |



The nearly overlapping bars demonstrate why approximations can be useful for simplifying calculations.

Other applications include rare insurance claims, equipment failures, network errors and arrivals at service centres, provided the relevant modelling assumptions are reasonable.

## 5.10 Correlation and relationships between variables

Correlation describes the strength and direction of association between variables.



**correlation — static default state**



![Strong positive](diagrams/correlation-25.svg)

**Strong positive**



![Strong negative](diagrams/correlation-26.svg)

**Strong negative**



![Little linear correlation](diagrams/correlation-27.svg)

**Little linear correlation**



![Nonlinear relationship](diagrams/correlation-28.svg)

**Nonlinear relationship**



| Relationship | Real-life example |
|---|---|
| Positive | Study time and examination marks may increase together |
| Negative | Product price and demand may move in opposite directions |
| Little correlation | Shoe size and examination marks |
| Nonlinear | Enzyme activity and temperature |

A weak linear correlation does not necessarily mean that there is no relationship.

## 5.11 Linear regression and prediction

Regression estimates the relationship between a dependent variable and one or more independent variables.

For simple linear regression:



$$
\hat y=a+bx
$$



Suppose the following synthetic dataset represents daily study time and student marks.

| Study hours | Mark |
|---:|---:|
| 1 | 48% |
| 2 | 52% |
| 3 | 59% |
| 4 | 62% |
| 5 | 70% |
| 6 | 72% |
| 7 | 79% |
| 8 | 86% |

### Visual 14 — Interactive regression laboratory



**BIH Regression Studio — static default state**



Inputs: hours: 5.5.

![Study time regression](diagrams/regression-29.svg)


Least-squares fit: ŷ = 42.000 + 5.333x

Predicted assessment mark **71.33%**

Regression predictions are estimates, not guarantees. Study hours alone do not determine an examination result.



For a student studying 6 hours:



$$
\hat y=42+5.333(6)
$$





$$
\hat y\approx74\%
$$



The observed mark is 72%, giving a residual of:



$$
e=y-\hat y=72-74=-2
$$



### Industrial and scientific applications

| Industry | Independent variable | Predicted variable |
|---|---|---|
| Chemistry | Solution concentration | Absorbance |
| Energy | Electrical current | Voltage under ohmic conditions |
| Retail | Advertising expenditure | Sales |
| Agriculture | Rainfall | Crop yield |
| Education | Study time | Assessment performance |
| Cloud computing | Number of active users | Server resource consumption |

### Scientific application — Calibration curves

Using the Beer–Lambert relationship, a chemist can estimate an unknown concentration from measured absorbance within an appropriate linear calibration range.



**calibration — static default state**



![Data chart](diagrams/calibration-30.svg)


**Absorbance

Chart data



| Category | Absorbance |
| --- | --- |
| 0 | 0 |
| 2 | 0.14 |
| 4 | 0.28 |
| 6 | 0.42 |
| 8 | 0.56 |
| 10 | 0.7 |



For the illustrative calibration equation:



$$
A=0.07C
$$



If the absorbance of an unknown sample is 0.35:



$$
C=\frac{0.35}{0.07}
$$





$$
\boxed{C\approx5.00\text{ mg/L}}
$$



This makes regression directly applicable to analytical chemistry and materials science.

## 5.12 Hypothesis testing

Hypothesis testing evaluates whether observed data provides sufficient statistical evidence against a stated null hypothesis.

### Visual 15 — Interactive industrial hypothesis test

A production line is designed to manufacture components with a mean mass of 100 g.

Assume the population standard deviation is known to be 12 g, and an independent random sample of 36 components is collected.



$$
H_0:\mu=100
$$





$$
H_1:\mu\ne100
$$





**Two-sided Z-test · Significance level = 5% — static default state**



Inputs: mean: 104.

![Probability distribution](diagrams/hypothesis-31.svg)



Test statistic **Z = 2.00**

Approximate p-value **0.0455**

**Reject the null hypothesis**
There is statistically significant evidence that the population mean differs from 100 g.



Students must understand that statistical significance is not necessarily the same as practical importance.

A statistically significant difference of 0.1 g may be irrelevant for some industrial applications, while a difference of 5 g could be costly.

Additional visual lessons should explain:

- Type I and Type II errors.
- Statistical power.
- Effect sizes.
- Independent and paired t-tests.
- Chi-square distributions and independence testing.
- ANOVA and variation between groups.

## 5.13 Time series analysis and forecasting

A time series is a collection of observations recorded in chronological order.

### Visual 16 — Actual observations and moving averages



**moving average — static default state**



![Data chart](diagrams/moving-average-32.svg)


**Monthly sales  **3-month moving average

Chart data



| Category | Monthly sales | 3-month moving average |
| --- | --- | --- |
| Jan | 100 | — |
| Feb | 120 | — |
| Mar | 110 | 110 |
| Apr | 150 | 126.67 |
| May | 140 | 133.33 |
| Jun | 170 | 153.33 |
| Jul | 160 | 156.67 |
| Aug | 200 | 176.67 |
| Sep | 190 | 183.33 |
| Oct | 230 | 206.67 |
| Nov | 220 | 213.33 |
| Dec | 270 | 240 |



A simple forecast of January sales using the previous three months is:



$$
\hat y_{\text{Jan}}=\frac{230+220+270}{3}
$$





$$
\boxed{\hat y_{\text{Jan}}\approx240\text{ units}}
$$



This approximation may underestimate future sales when there is an increasing trend.

### Understanding time series components



**time components — static default state**



###### Trend



![Trend](diagrams/time-components-33.svg)


Long-term increase or decrease

###### Seasonality



![Seasonality](diagrams/time-components-34.svg)


Patterns that repeat at regular intervals

###### Random variation



![Random variation](diagrams/time-components-35.svg)


Unpredictable fluctuations

###### Combined time series



![Combined time series](diagrams/time-components-36.svg)


Trend, seasonality and random fluctuations together



Applications include electricity demand forecasting, stock management, website traffic, weather analysis and server capacity planning.

## 5.14 Python implementation of applied statistics

Learners should reproduce the mathematical calculations in Python using their existing NumPy, Pandas and Matplotlib knowledge, alongside introductory SciPy.

~~~python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

## Illustrative normal population
mean = 500
standard_deviation = 5

x = np.linspace(480, 520, 400)

density = norm.pdf(
    x,
    loc=mean,
    scale=standard_deviation
)

plt.plot(x, density)

plt.fill_between(
    x, density,
    where=(x >= 490) & (x <= 510),
    alpha=0.4
)

plt.xlabel("Bottle volume (mL)")
plt.ylabel("Probability density")
plt.title("Manufacturing volume distribution")
plt.show()
~~~

The code should be executable inside a laboratory, with the resulting graph rendered immediately and the variables editable.

### Proposed expansion of statistics laboratories

| Laboratory | Practical investigation |
|---|---|
| DF005-L01 | Sampling and confidence intervals |
| DF005-L02 | Hypothesis testing |
| DF005-L03 | Correlation and regression |
| DF005-L04 | Histograms and probability distributions |
| DF005-L05 | Accuracy, precision and uncertainty |
| DF005-L06 | Manufacturing quality control |
| DF005-L07 | Binomial and Poisson approximations |
| DF005-L08 | Z-scores and feature standardisation |
| DF005-L09 | Outlier detection and box plots |
| DF005-L10 | Central limit theorem simulations |
| DF005-L11 | Scientific calibration curves |
| DF005-L12 | Time series forecasting |
| DF005-L13 | Survey analysis and population estimation |
| DF005-L14 | Comparing multiple groups |
| DF005-L15 | Applied statistics competency project |

#### Inference, effect size and assumptions

A confidence interval quantifies uncertainty under a sampling model; a p-value measures compatibility with the null model, not the probability that the null is true. Effect size addresses practical magnitude. Independent sampling, distributional assumptions and model fit must be checked before interpreting either.

A tiny statistically detectable change may not justify a business intervention. Report the estimated difference, interval, sampling assumptions and a threshold of practical importance; inspect residuals for regression.
