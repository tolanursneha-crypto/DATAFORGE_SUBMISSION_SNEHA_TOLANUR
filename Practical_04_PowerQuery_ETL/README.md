# Practical 04 - Power Query ETL\n\nWorkspace for ETL and Power Query exercises.\n
# Practical 04 – Power Query ETL

## Objective
To perform ETL (Extract, Transform, Load) operations using Power Query in Power BI and prepare a clean dataset for analysis.

## Software Used
- Microsoft Power BI Desktop
- Power Query Editor

## Dataset
- Superstore Train Dataset (train.csv)

## Steps Performed

1. Opened Microsoft Power BI Desktop.
2. Imported the dataset using **Get Data → Text/CSV**.
3. Opened the dataset in **Power Query Editor**.
4. Promoted the first row as column headers.
5. Verified and corrected data types:
   - Row ID → Whole Number
   - Order ID → Text
   - Order Date → Date
   - Ship Date → Date
   - Sales → Decimal Number
   - Profit → Decimal Number
6. Checked for blank rows and removed them if present.
7. Checked for duplicate rows and removed them if present.
8. Applied all transformations.
9. Clicked **Close & Apply** to load the cleaned data into Power BI.
10. Saved the Power BI project in the **03_powerbi** folder.
11. Saved the final output screenshot in the **05_outputs** folder.

## Output
- Successfully cleaned and transformed the dataset using Power Query.
- Loaded the processed data into Power BI Report View without errors.

## Folder Structure

```
Practical_04_PowerQuery_ETL
│
├── 01_data
├── 02_notebooks
├── 03_powerbi
│   └── Practical_04_PowerQuery_ETL.pbix
├── 03_scripts
├── 04_reports
├── 05_outputs
│   └── p4_output.png
└── README.md
```

## Conclusion
The ETL process was successfully completed using Power Query. The dataset was cleaned, transformed, and loaded into Power BI for further analysis and reporting.