-- Day 1: ranking functions
-- Table: employees(name, salary)

-- ROW_NUMBER: a unique number for every row, ties included
SELECT name, salary,
  ROW_NUMBER() OVER (ORDER BY salary DESC) AS rn
FROM employees;

-- RANK: ties share a rank, and the next rank is skipped
SELECT name, salary,
  RANK() OVER (ORDER BY salary DESC) AS rnk
FROM employees;

-- DENSE_RANK: ties share a rank, and no rank is skipped
SELECT name, salary,
  DENSE_RANK() OVER (ORDER BY salary DESC) AS d_rnk
FROM employees;

-- Employees with the second-highest salary
WITH r AS (
  SELECT name, salary,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS rk
  FROM employees
)
SELECT name, salary FROM r WHERE rk = 2;
