# Report P2\n\nSummary of Practical 02 activities.\n
# Practical 2: Statistics and Outlier Detection

## 1. Problem Statement

The objective of this practical is to perform descriptive statistical analysis on the given dataset and identify outliers using Microsoft Excel. Statistical measures help summarize the dataset and provide insights into its distribution.

---

## 2. Concept Elaborated

Descriptive statistics are numerical measures that summarize and describe the characteristics of a dataset.

The following statistical measures are used:

- Count – Number of observations
- Sum – Total of all values
- Mean – Average value
- Median – Middle value
- Mode – Most frequently occurring value
- Minimum – Smallest value
- Maximum – Largest value
- Range – Difference between maximum and minimum values
- Standard Deviation – Measures data dispersion
- Variance – Measures variability of the dataset

Outliers are unusual values that are significantly different from the rest of the data. They are detected using the Interquartile Range (IQR) method.

---

## 3. Execution Steps

1. Created the Practical_02_Statistics_Outliers folder structure.
2. Copied train.csv into the 01_data/raw folder.
3. Opened the dataset in Microsoft Excel.
4. Inspected the dataset for missing values.
5. Checked for duplicate records.
6. Identified data types of all columns.
7. Identified the numerical column (Sales) for statistical analysis.
8. Calculated descriptive statistics:
   - Count
   - Sum
   - Mean
   - Median
   - Mode
   - Minimum
   - Maximum
   - Range
   - Standard Deviation
   - Variance
9. Calculated Quartiles (Q1, Q2, Q3).
10. Calculated the Interquartile Range (IQR).
11. Calculated Lower Limit and Upper Limit.
12. Identified outliers using the IQR method.
13. Created a Box & Whisker chart.
14. Saved screenshots in the 05_outputs folder.

---

## 4. Explicit Answers to Guide Questions

### Q1. What is Mean?

Mean is the average of all numerical values in the dataset.

### Q2. What is Median?

Median is the middle value after arranging the data in ascending order.

### Q3. What is Mode?

Mode is the value that occurs most frequently in the dataset.

### Q4. What is Standard Deviation?

Standard deviation measures how far the data values are spread from the mean.

### Q5. What is Variance?

Variance measures the degree of spread in the dataset.

### Q6. What is an Outlier?

An outlier is a value that is significantly higher or lower than the other values.

### Q7. How are Outliers detected?

Outliers are detected using the IQR method.

Lower Limit = Q1 − (1.5 × IQR)

Upper Limit = Q3 + (1.5 × IQR)

Any value below the Lower Limit or above the Upper Limit is considered an outlier.

---

## 5. Observations

- The dataset contains 9,800 records and 18 columns.
- One missing value was identified during inspection (if applicable to your observations).
- No duplicate records were found.
- The Sales column was selected for statistical analysis.
- The Box & Whisker chart helped visualize the distribution of sales values and identify outliers.

---

## 6. Final Conclusion

The dataset was successfully analyzed using descriptive statistics. Measures such as mean, median, mode, variance, and standard deviation were calculated. Outliers were identified using the IQR method, and the Box & Whisker chart provided a clear visualization of the data distribution. This analysis improves understanding of the dataset and prepares it for further data analysis and visualization.
