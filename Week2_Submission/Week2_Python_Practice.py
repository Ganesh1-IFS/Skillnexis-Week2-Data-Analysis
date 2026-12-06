"""Skillnexis Week 2: Python for Data Analysis practice."""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "practice_data"


def main() -> None:
    # Question 1: Load a CSV file and inspect the dataset.
    students = pd.read_csv(DATA_DIR / "students.csv")
    print("QUESTION 1 – STUDENT DATA")
    print("First five rows:\n", students.head(), sep="")
    print("Shape:", students.shape)
    print("Columns:", students.columns.tolist())
    print("\nInfo:")
    students.info()
    print("\nDescriptive statistics:\n", students.describe(include="all"), sep="")

    # Question 2: Check missing values and duplicates.
    print("\nQUESTION 2 – DATA QUALITY")
    print("Missing values:\n", students.isnull().sum(), sep="")
    print("Duplicate rows:", students.duplicated().sum())
    students_clean = students.drop_duplicates().copy()
    # Fill numeric missing values with each column's median, if any exist.
    numeric_cols = students_clean.select_dtypes(include="number").columns
    for column in numeric_cols:
        if students_clean[column].isna().any():
            students_clean[column] = students_clean[column].fillna(students_clean[column].median())
    print("Cleaned shape:", students_clean.shape)

    # Load practice sales data for Questions 3–5.
    sales = pd.read_csv(DATA_DIR / "sales.csv")

    # Question 3: Group by category and calculate total revenue.
    print("\nQUESTION 3 – TOTAL REVENUE BY CATEGORY")
    revenue_by_category = sales.groupby("Category", as_index=False)["Revenue"].sum()
    print(revenue_by_category.sort_values("Revenue", ascending=False).to_string(index=False))

    # Question 4: Sort by multiple columns.
    print("\nQUESTION 4 – SORT BY DEPARTMENT AND MARKS")
    sorted_students = students_clean.sort_values(
        by=["Department", "Marks"], ascending=[True, False]
    )
    print(sorted_students.to_string(index=False))

    # Question 5: Correlation matrix for numeric columns.
    print("\nQUESTION 5 – CORRELATION MATRIX")
    print(sales.corr(numeric_only=True))


if __name__ == "__main__":
    main()
