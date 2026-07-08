# Report P4

Summary of Practical 04 activities.

## Power Query vs Manual Excel Cleaning

Power Query is a repeatable ETL process that records every transformation step so the same logic can be applied to new CSV files without redoing the work manually. Manual Excel cleaning is one-off: it requires clicking, copying, and fixing each issue by hand, which is slower and riskier when the data changes.

## Transformation That Saves Time on New CSV Data

A transformation that saves time is a reusable rule such as promoting headers, setting correct data types, removing invalid rows, and adding conditional or extracted columns in Power Query. Once built, that pipeline can refresh on new CSV imports automatically instead of repeating the same cleanup steps manually.
