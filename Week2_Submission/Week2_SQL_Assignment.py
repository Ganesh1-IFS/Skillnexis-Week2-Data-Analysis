"""Skillnexis Week 2: SQL for Data Analysis using SQLite."""
from pathlib import Path
import sqlite3
import sys
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "SQL_Sales_Dataset_200_Rows.csv"
DB_PATH = BASE_DIR / "week2_sales.db"


def print_query(connection: sqlite3.Connection, title: str, query: str) -> None:
    print(f"\n{title}")
    result = pd.read_sql_query(query, connection)
    print(result.to_string(index=False))


def main() -> None:
    if not CSV_PATH.exists():
        print("Course SQL CSV dataset not found.")
        print(f"Please copy the 200-row course CSV to: {CSV_PATH}")
        print("Rename it exactly: SQL_Sales_Dataset_200_Rows.csv")
        sys.exit(1)

    sales_df = pd.read_csv(CSV_PATH)
    required_columns = {
        "order_id", "customer_name", "order_date", "category",
        "sub_category", "product_name", "quantity", "unit_price",
        "total_price", "region"
    }
    missing_columns = required_columns.difference(sales_df.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")

    with sqlite3.connect(DB_PATH) as connection:
        sales_df.to_sql("sales", connection, if_exists="replace", index=False)
        print("Loaded rows:", len(sales_df))

        print("\nQUESTION 1 – SELECT / WHERE")
        print_query(connection, "Electronics orders:", """
            SELECT order_id, customer_name, product_name, total_price
            FROM sales
            WHERE category = 'Electronics'
            LIMIT 10;
        """)

        print_query(connection, "QUESTION 2 – GROUP BY / SUM:", """
            SELECT category, SUM(total_price) AS total_revenue
            FROM sales
            GROUP BY category
            ORDER BY total_revenue DESC;
        """)

        print_query(connection, "QUESTION 3 – ORDER BY:", """
            SELECT order_id, customer_name, total_price
            FROM sales
            ORDER BY total_price DESC
            LIMIT 10;
        """)

        print_query(connection, "QUESTION 4 – COUNT / SUM / AVG:", """
            SELECT COUNT(*) AS total_orders,
                   SUM(total_price) AS total_revenue,
                   AVG(total_price) AS average_order_value
            FROM sales;
        """)

        # Create an aggregate table from sales solely to demonstrate JOIN syntax.
        connection.execute("DROP TABLE IF EXISTS customer_summary;")
        connection.execute("""
            CREATE TABLE customer_summary AS
            SELECT customer_name,
                   COUNT(*) AS total_orders,
                   SUM(total_price) AS total_spent
            FROM sales
            GROUP BY customer_name;
        """)
        print_query(connection, "QUESTION 5 – INNER JOIN (derived summary table):", """
            SELECT s.order_id, s.customer_name, s.total_price,
                   c.total_orders, c.total_spent
            FROM sales AS s
            INNER JOIN customer_summary AS c
                ON s.customer_name = c.customer_name
            ORDER BY s.total_price DESC
            LIMIT 10;
        """)

        print_query(connection, "QUESTION 6 – SUBQUERY (orders above average):", """
            SELECT order_id, customer_name, total_price
            FROM sales
            WHERE total_price > (SELECT AVG(total_price) FROM sales)
            ORDER BY total_price DESC;
        """)

        print_query(connection, "QUESTION 7 – CASE STATEMENT:", """
            SELECT order_id, customer_name, total_price,
                   CASE
                       WHEN total_price > 20000 THEN 'High'
                       WHEN total_price >= 10000 THEN 'Medium'
                       ELSE 'Low'
                   END AS order_value_category
            FROM sales
            ORDER BY total_price DESC;
        """)

        print_query(connection, "TOP 10 CUSTOMERS BY TOTAL SPENDING:", """
            SELECT customer_name,
                   COUNT(*) AS total_orders,
                   SUM(total_price) AS total_spent,
                   AVG(total_price) AS average_order_value
            FROM sales
            GROUP BY customer_name
            ORDER BY total_spent DESC
            LIMIT 10;
        """)

    print(f"\nSQLite database saved at: {DB_PATH}")
    print("SQL assignment completed.")


if __name__ == "__main__":
    main()
