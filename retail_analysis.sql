-- RETAILPULSE SQL ANALYSIS

-- 1. Total Sales and Profit
SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore;


-- 2. Total Orders and Customers
SELECT
    COUNT(DISTINCT [Order ID]) AS Total_Orders,
    COUNT(DISTINCT [Customer ID]) AS Total_Customers
FROM superstore;


-- 3. Category-wise Performance
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;


-- 4. Loss-making Subcategories
SELECT
    [Sub-Category],
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY [Sub-Category]
HAVING SUM(Profit) < 0
ORDER BY Total_Profit;


-- 5. Regional Performance
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Profit DESC;

-- 6. Discount Analysis
SELECT
    Discount,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM superstore
GROUP BY Discount
ORDER BY Discount;

-- 7. Yearly Performance
SELECT
    CASE
        WHEN LENGTH([Order Date]) >= 8
        THEN SUBSTR([Order Date], -4)
    END AS Year,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Year
ORDER BY Year;