-- Skillnexis Week 2 SQL assignment (SQLite syntax).
-- Run Week2_SQL_Assignment.py first to create the sales and customer_summary tables.

-- 1. SELECT and WHERE
SELECT order_id, customer_name, product_name, total_price
FROM sales
WHERE category = 'Electronics';

-- 2. GROUP BY and SUM
SELECT category, SUM(total_price) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;

-- 3. ORDER BY: highest-value orders
SELECT order_id, customer_name, total_price
FROM sales
ORDER BY total_price DESC
LIMIT 10;

-- 4. Aggregate functions
SELECT COUNT(*) AS total_orders,
       SUM(total_price) AS total_revenue,
       AVG(total_price) AS average_order_value
FROM sales;

-- 5. INNER JOIN: customer_summary is derived from sales for JOIN practice.
SELECT s.order_id, s.customer_name, s.total_price,
       c.total_orders, c.total_spent
FROM sales AS s
INNER JOIN customer_summary AS c
    ON s.customer_name = c.customer_name;

-- 6. Subquery: orders above the overall average order value
SELECT order_id, customer_name, total_price
FROM sales
WHERE total_price > (SELECT AVG(total_price) FROM sales)
ORDER BY total_price DESC;

-- 7. CASE statement: classify order value
SELECT order_id, customer_name, total_price,
       CASE
           WHEN total_price > 20000 THEN 'High'
           WHEN total_price >= 10000 THEN 'Medium'
           ELSE 'Low'
       END AS order_value_category
FROM sales;

-- 8. Top 10 customers by total spending
SELECT customer_name,
       COUNT(*) AS total_orders,
       SUM(total_price) AS total_spent,
       AVG(total_price) AS average_order_value
FROM sales
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;
