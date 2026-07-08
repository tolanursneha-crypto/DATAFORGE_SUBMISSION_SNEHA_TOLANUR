# Report P1\n\nSummary of Practical 01 activities.\n
# Practical 1: Dataset Acquisition, Data Dictionary and Workspace Audit

## 1. Problem Statement

The objective of this practical is to acquire the given dataset, organize the project workspace using a standard folder structure, and prepare a Data Dictionary that explains the purpose and data type of each column. This helps in understanding the dataset before performing data analysis.

---

## 2. Concept Elaborated

Dataset acquisition is the process of collecting and storing data for analysis. A well-organized workspace makes project management easier and improves collaboration.

A Data Dictionary is a document that describes each column in the dataset, including:
- Column Name
- Data Type
- Description

The dataset used (`train.csv`) contains sales transaction details such as order information, customer details, product details, shipping information, and sales amount. Understanding these fields is essential before cleaning or analyzing the data.

---

## 3. Execution Steps

1. Created the project folder `Practical_01_Excel_Cleaning`.
2. Created the required subfolders:
   - `00_admin`
   - `01_data/raw`
   - `01_data/processed`
   - `02_notebooks`
   - `03_scripts`
   - `04_reports`
   - `05_outputs`
3. Copied `train.csv` into `01_data/raw`.
4. Opened the dataset using Microsoft Excel/VS Code.
5. Examined all column names and identified their data types.
6. Created `data_dictionary.md` inside the `00_admin` folder.
7. Created `README.md` describing the practical and folder structure.
8. Saved all documentation in their respective folders.

---

## 4. Explicit Answers to Guide Questions

### Q1. What is one row in this dataset representing?

**Answer:**

One row represents a single sales transaction. It contains complete information about one order, including customer details, product details, shipping details, and sales amount.

---

### Q2. Which columns look numerical, categorical, and date/time?

**Answer:**

**Numerical Columns**
- Row ID
- Postal Code
- Sales

**Categorical Columns**
- Order ID
- Ship Mode
- Customer ID
- Customer Name
- Segment
- Country
- City
- State
- Region
- Product ID
- Category
- Sub-Category
- Product Name

**Date/Time Columns**
- Order Date
- Ship Date

---

### Q3. What can go wrong if a team starts analysis without a data dictionary?

**Answer:**

- Columns may be misunderstood.
- Incorrect data types may be assigned.
- Analysis results may become inaccurate.
- Team members may interpret columns differently.
- Data cleaning becomes difficult.
- Time and effort may be wasted due to confusion.

---

## 5. Final Conclusion

In this practical, the dataset was successfully acquired and organized using a standard project folder structure. A Data Dictionary was created to explain every column in the dataset. Proper documentation was prepared, making the dataset ready for data cleaning, analysis, and visualization in the upcoming practicals.