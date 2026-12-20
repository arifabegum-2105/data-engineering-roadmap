-- Day 5: JOINs
-- Tables: students(id, name, dept), salary(id, salary)

-- INNER JOIN: only students that have a salary row
SELECT students.name, salary.salary
FROM students
INNER JOIN salary
  ON students.id = salary.id;

-- LEFT JOIN: every student, with NULL where there is no salary row
SELECT students.name, salary.salary
FROM students
LEFT JOIN salary
  ON students.id = salary.id;

-- Students with no salary row (use IS NULL, never = NULL)
SELECT students.name
FROM students
LEFT JOIN salary
  ON students.id = salary.id
WHERE salary.id IS NULL;

-- Salary above 12000
SELECT students.name, salary.salary
FROM students
INNER JOIN salary
  ON students.id = salary.id
WHERE salary.salary > 12000;

-- Extra practice
-- DS students and their salaries (text uses single quotes)
SELECT students.name, salary.salary
FROM students
INNER JOIN salary
  ON students.id = salary.id
WHERE students.dept = 'DS';

-- Students with salary below 20000
SELECT students.name, salary.salary
FROM students
INNER JOIN salary
  ON students.id = salary.id
WHERE salary.salary < 20000;

-- Students in alphabetical order
SELECT name
FROM students
ORDER BY name;

-- Number of students in each department
SELECT dept, COUNT(*) AS total
FROM students
GROUP BY dept;
