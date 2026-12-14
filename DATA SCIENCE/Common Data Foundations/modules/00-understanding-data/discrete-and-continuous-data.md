# Discrete and Continuous Data

Quantitative data describes quantities. A discrete variable takes separate, countable values; a continuous variable can take any value in an interval in an ideal measurement model.

## Discrete data
A warehouse can contain 0, 1, 2 or 3 sealed boxes, but not 2.4 sealed boxes. A network monitor counts 7 failed login attempts, a hospital records 12 admissions, and a laboratory counts 25 samples. All are discrete counts. Discrete does not always mean whole numbers: a marking system that awards half marks has separate permitted values such as 6, 6.5 and 7.

## Continuous data
Temperature, mass, distance and elapsed time are examples of continuous quantities. A thermometer might record 26.7 °C; a finer instrument might record 26.75 °C. The readings are rounded to the instrument's precision; the underlying temperature is still modelled as continuous.

| Situation | Variable | Type |
| --- | --- | --- |
| Retail | Items sold | Discrete |
| Agriculture | Rainfall depth | Continuous |
| Networking | Failed login count | Discrete |
| Networking | Response time | Continuous |
| Chemistry | Mass of a sample | Continuous |
| Manufacturing | Number of defective products | Discrete |

## Worked variations

A shop records 3, 4 and 5 purchases. The count is discrete even if the average is fractional. A factory measures a metal rod as 2.35 m; a more precise instrument could report 2.351 m. The rod length is continuous. A server records 8 failed logins and 24.6 milliseconds response time; these are different types of quantitative data.

```python
counts = [3, 4, 5]
average = sum(counts) / len(counts)
print(average)
```

The output is 4.0. The original counts remain discrete. A fractional mean would not change their classification.

## Common mistakes
A number is not necessarily a quantitative measurement: a student identifier is a label. A rounded continuous measurement does not become a count merely because a device displays an integer. Identify what the variable represents before classifying it.

## Explore
Compare the counter and measurement demonstration on the lesson page. Changing a whole-item count moves between separate values; changing measurement precision changes the displayed reading rather than the underlying quantity.
