-- Day 4: GROUP BY and HAVING
-- Table: employees(name, dept, salary)

-- Employees per department
SELECT dept, COUNT(*) AS total
FROM employees
GROUP BY dept;

-- Total salary per department
SELECT dept, SUM(salary) AS total_sal
FROM employees
GROUP BY dept;

-- Departments with an average salary above 70000 (HAVING filters groups)
SELECT dept, AVG(salary) AS avg_sal
FROM employees
GROUP BY dept
HAVING AVG(salary) > 70000;

-- WHERE and HAVING together: WHERE filters rows first, HAVING filters groups after
SELECT dept, AVG(salary) AS avg_sal
FROM employees
WHERE salary > 60000
GROUP BY dept
HAVING AVG(salary) > 70000;
