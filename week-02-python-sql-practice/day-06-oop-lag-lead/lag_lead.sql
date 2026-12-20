-- Day 6: LAG and LEAD (a row looks at its neighbour)
-- Table: sales(month_no, sales)

-- Previous month's sales
SELECT month_no, sales,
  LAG(sales) OVER (ORDER BY month_no) AS prev_sales
FROM sales;

-- Next month's sales
SELECT month_no, sales,
  LEAD(sales) OVER (ORDER BY month_no) AS next_sales
FROM sales;

-- Change from the previous month (the minus sign is plain subtraction)
SELECT month_no, sales,
  sales - LAG(sales) OVER (ORDER BY month_no) AS change
FROM sales;

-- Previous month's sales, showing 0 instead of NULL for the first month
SELECT month_no, sales,
  LAG(sales, 1, 0) OVER (ORDER BY month_no) AS prev_sales
FROM sales;
