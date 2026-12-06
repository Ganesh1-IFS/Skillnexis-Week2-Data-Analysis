import pandas as pd
import sqlite3
df=pd.read_csv("C:/Users/gkurm/Downloads/SQL_Sales_Dataset_200_Rows.xlsx - Sheet1.csv")
connection=sqlite3.connect("sales.db")
df.to_sql("sales",connection,if_exists="replace",index=False)
print("Database created Successfully!!!")

# Execute SQL inside
cursor=connection.cursor()
cursor.execute("""
SELECT *
FROM sales
WHERE category = 'Electronics';
""")
results=cursor.fetchall()
for row in results:
    print(row)

##### GROUP BY #####

cursor.execute("""
SELECT category,SUM(total_price) AS total_revenue
FROM sales
GROUP BY category;
""")
for row in cursor.fetchall():
    print(row)

##### ORDER BY ######

cursor.execute("""
SELECT category,SUM(total_price) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;
""")
for row in cursor.fetchall():
    print(row)

##### Aggregate functions #####
cursor.execute("""
SELECT
      COUNT(*) AS total_orders,
      SUM(total_price) AS total_sales,
      AVG(total_price) AS average_order_value
FROM sales;
""")
print(cursor.fetchone())
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_summary AS
SELECT customer_name,
       COUNT(*) AS total_orders,
       SUM(total_price) AS total_spent
FROM sales
GROUP BY customer_name;
""")

cursor.execute("""
SELECT s.order_id, s.customer_name,
       s.total_price, c.total_spent
FROM sales s
INNER JOIN customer_summary c
ON s.customer_name = c.customer_name
LIMIT 10;
""")

for row in cursor.fetchall():
    print(row)

######## CASE statements ########

cursor.execute("""
SELECT
    order_id,
    customer_name,
    total_price,
    CASE
        WHEN total_price > 20000 THEN 'High'
        WHEN total_price >= 10000 THEN 'Medium'
        ELSE 'Low'
    END AS order_category
FROM sales;
""")

print("Order Classification:")

for row in cursor.fetchall():
    print(row)

#Find the top 10 customers by total spending

cursor.execute("""
SELECT
    customer_name,
    COUNT(*) AS total_orders,
    SUM(total_price) AS total_spent,
    AVG(total_price) AS average_order_value
FROM sales
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;
""")

print("Top 10 Customers:")
for row in cursor.fetchall():
    print(row)


cursor.execute("""
SELECT
    COUNT(*) AS total_orders,
    SUM(total_price) AS total_revenue,
    AVG(total_price) AS average_order_value
FROM sales;
""")

print("Overall Sales Summary:")
print(cursor.fetchone())
