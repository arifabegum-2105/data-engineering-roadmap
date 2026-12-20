-- Day 2: PARTITION BY (a fresh ranking inside each group)
-- Table: employees(emp_id, emp_name, dept, salary)

-- Rank employees by salary within each department
SELECT emp_id, emp_name, dept, salary,
  RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rk
FROM employees;

-- Same with ROW_NUMBER
SELECT emp_id, emp_name, dept, salary,
  ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC) AS r_num
FROM employees;

-- Highest-paid employee in each department
WITH r AS (
  SELECT emp_name, emp_id, salary, dept,
    RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rk
  FROM employees
)
SELECT * FROM r WHERE rk = 1;

-- Top 2 earners in each department
WITH r AS (
  SELECT emp_name, emp_id, salary, dept,
    RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rk
  FROM employees
)
SELECT * FROM r WHERE rk <= 2;
