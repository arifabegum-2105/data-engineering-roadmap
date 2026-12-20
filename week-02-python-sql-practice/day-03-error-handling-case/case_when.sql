-- Day 3: CASE (SQL's if / elif / else)
-- Table: employees(name, dept, salary)

-- Two levels
SELECT name, salary,
  CASE
    WHEN salary >= 80000 THEN 'High'
    ELSE 'Low'
  END AS level
FROM employees;

-- Three levels: the first true WHEN wins, so the biggest condition goes first
SELECT name, salary,
  CASE
    WHEN salary >= 80000 THEN 'High'
    WHEN salary >= 65000 THEN 'Medium'
    ELSE 'Low'
  END AS level
FROM employees;

-- A Yes / No flag column
SELECT name, dept,
  CASE
    WHEN dept = 'IT' THEN 'Yes'
    ELSE 'No'
  END AS it_staff
FROM employees;
