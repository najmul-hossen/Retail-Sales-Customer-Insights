-- Run in PostgreSQL after importing data/retail_sales.csv as retail_sales.
-- 1. Overall KPIs
SELECT ROUND(SUM(net_sales)::numeric, 2) AS total_revenue,
       COUNT(DISTINCT order_id) AS total_orders,
       COUNT(DISTINCT customer_id) AS unique_customers,
       SUM(quantity) AS units_sold
FROM retail_sales;

-- 2. Monthly revenue trend
SELECT DATE_TRUNC('month', order_date)::date AS month,
       ROUND(SUM(net_sales)::numeric, 2) AS revenue
FROM retail_sales GROUP BY 1 ORDER BY 1;

-- 3. Category performance
SELECT category, SUM(net_sales) AS revenue, SUM(quantity) AS units_sold,
       COUNT(DISTINCT order_id) AS orders
FROM retail_sales GROUP BY category ORDER BY revenue DESC;

-- 4. Regional performance
SELECT region, ROUND(SUM(net_sales)::numeric, 2) AS revenue
FROM retail_sales GROUP BY region ORDER BY revenue DESC;

-- 5. Online vs in-store
SELECT sales_channel, SUM(net_sales) AS revenue,
       COUNT(DISTINCT order_id) AS orders
FROM retail_sales GROUP BY sales_channel;

-- 6. Top 10 customers by lifetime revenue
SELECT customer_id, ROUND(SUM(net_sales)::numeric, 2) AS lifetime_revenue,
       COUNT(DISTINCT order_id) AS order_count
FROM retail_sales GROUP BY customer_id
ORDER BY lifetime_revenue DESC LIMIT 10;

-- 7. Discount impact
SELECT CASE WHEN discount_rate = 0 THEN 'No discount'
            WHEN discount_rate <= 0.10 THEN '1-10%'
            ELSE 'Above 10%' END AS discount_group,
       ROUND(SUM(net_sales)::numeric, 2) AS net_revenue,
       ROUND(AVG(net_sales)::numeric, 2) AS avg_line_sales
FROM retail_sales GROUP BY 1 ORDER BY 1;

-- 8. Customer age groups
SELECT CASE WHEN customer_age < 25 THEN '18-24'
            WHEN customer_age < 35 THEN '25-34'
            WHEN customer_age < 45 THEN '35-44'
            WHEN customer_age < 55 THEN '45-54'
            ELSE '55+' END AS age_group,
       COUNT(DISTINCT customer_id) AS customers,
       ROUND(SUM(net_sales)::numeric, 2) AS revenue
FROM retail_sales GROUP BY 1 ORDER BY 1;
