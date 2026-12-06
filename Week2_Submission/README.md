# Skillnexis Week 2 – Python & SQL for Data Analysis

This folder contains the Week 2 practice exercises and SQL assignment materials.

## Folder structure

```text
Week2_Submission/
├── README.md
├── requirements.txt
├── Week2_Python_Practice.py
├── Week2_SQL_Assignment.py
├── Week2_SQL_Queries.sql
└── practice_data/
    ├── students.csv
    └── sales.csv
```

## 1. Setup

Install the required Python package:

```bash
python -m pip install -r requirements.txt
```

Run the Python practice:

```bash
python Week2_Python_Practice.py
```

## 2. Python practice

`Week2_Python_Practice.py` demonstrates:

1. Loading a CSV file with Pandas and inspecting it.
2. Checking missing values and duplicates.
3. Grouping records by category and summing revenue.
4. Sorting by more than one column.
5. Creating a correlation matrix for numeric columns.

The two small CSV files in `practice_data/` are practice data for these exercises.

## 3. SQL assignment dataset

The SQL assignment uses the 200-row course dataset. Copy the original course CSV into this folder and name it:

```text
SQL_Sales_Dataset_200_Rows.csv
```

The expected columns are:

`order_id, customer_name, order_date, category, sub_category, product_name, quantity, unit_price, total_price, region`

The downloaded course file may have a longer filename similar to `SQL_Sales_Dataset_200_Rows.xlsx - Sheet1.csv`. Rename the CSV copy to the filename shown above. Do not rename it to `.xlsx`—it is a CSV file.

Run:

```bash
python Week2_SQL_Assignment.py
```

The script creates a local SQLite database named `week2_sales.db` and runs SELECT, GROUP BY, ORDER BY, aggregate, JOIN, subquery and CASE examples.

**JOIN note:** The source dataset contains a single `sales` table. To practise JOIN syntax, the script creates a `customer_summary` table by aggregating the sales table, then joins it back to `sales`. This is a derived practice table, not a separate customer table supplied with the dataset.

## 4. SQL query reference

`Week2_SQL_Queries.sql` contains the equivalent SQLite queries. Run the Python assignment first because it creates the `sales` and `customer_summary` tables used by the queries.

## 5. Submission checklist

- [ ] Add the official course CSV dataset if required by your instructor.
- [ ] Run both Python scripts successfully.
- [ ] Review the output and update this README with your own observations if required.
- [ ] Upload the files to your public GitHub repository and submit the repository URL.

The course materials supplied do not specify a deadline or a mandatory exact repository structure.
