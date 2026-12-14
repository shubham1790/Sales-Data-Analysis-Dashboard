-- Run these queries in SQLite using the sales table created by app.py
-- 1. Overall business KPIs
SELECT ROUND(SUM(Revenue),2) AS total_revenue,
       ROUND(SUM(Profit),2) AS total_profit,
       COUNT(DISTINCT Order_ID) AS total_orders,
       COUNT(DISTINCT Customer_ID) AS unique_customers
FROM sales;

-- 2. Monthly revenue trend
SELECT strftime('%Y-%m', Order_Date) AS sales_month,
       ROUND(SUM(Revenue),2) AS revenue
FROM sales
GROUP BY sales_month
ORDER BY sales_month;

-- 3. Regional performance
SELECT Region, ROUND(SUM(Revenue),2) AS revenue,
       ROUND(SUM(Profit),2) AS profit
FROM sales
GROUP BY Region
ORDER BY revenue DESC;

-- 4. Top 10 products
SELECT Product, SUM(Quantity) AS units_sold,
       ROUND(SUM(Revenue),2) AS revenue
FROM sales
GROUP BY Product
ORDER BY revenue DESC
LIMIT 10;

-- 5. Category profit margin
SELECT Category,
       ROUND(SUM(Profit),2) AS profit,
       ROUND(100.0*SUM(Profit)/NULLIF(SUM(Revenue),0),2) AS profit_margin_pct
FROM sales
GROUP BY Category
ORDER BY profit DESC;
