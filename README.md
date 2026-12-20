# Data Engineering Roadmap

My data engineering learning journey. I build small projects step by step and make sure I understand every line.

## Progress

### Week 1: Python ETL pipelines

| Day | What I built |
|-----|--------------|
| 1 | CSV to SQLite pipeline with pandas (ETL) |
| 2 | Same data as an ELT pipeline, cleaned with SQL |
| 3 | API to SQLite pipeline with requests and pandas (ETL) |
| 4 | CTEs and window functions in SQL (hottest hour per day) |

### Week 2: Python and SQL practice

| Day | Python | SQL |
|-----|--------|-----|
| 1 | Dictionary methods | Ranking: ROW_NUMBER, RANK, DENSE_RANK |
| 2 | List comprehensions, API extraction | PARTITION BY |
| 3 | Error handling (try/except), pandas cleaning | CASE WHEN |
| 4 | CSV and JSON file handling | GROUP BY and HAVING |
| 5 | pandas filtering and groupby | INNER JOIN vs LEFT JOIN |
| 6 | OOP basics (a Student class) | LAG and LEAD |

Each Week 2 day folder has a Python file and a SQL file.

## Week 1 details

### Day 1: Sales pipeline (ETL)

- **Extract:** read `sales.csv` with `pd.read_csv`
- **Transform:** removed duplicate rows and converted `order_date` from string to datetime. The missing `amount` is left as `NULL` on purpose, so `AVG()` ignores it instead of treating it as a free order.
- **Load:** wrote the clean data to a SQLite table with `if_exists="replace"`, so re-running the script gives the same result.

### Day 2: Sales pipeline (ELT)

- **Extract and Load:** loaded the raw data, duplicates included, into a `sales_raw` table.
- **Transform:** created a `sales_clean` table with SQL (`SELECT DISTINCT`) inside the database. The raw table stays untouched, so I can change the cleaning rules without extracting again.

### Day 3: Weather API pipeline (ETL)

- **Extract:** requested hourly temperature data from the Open-Meteo API with `requests`, and used `raise_for_status()` so the script stops with a clear error if the request fails.
- **Transform:** turned the JSON response into a pandas table (168 rows, one per hour for 7 days).
- **Load:** wrote the table to SQLite with `if_exists="replace"`, so each run holds the latest forecast.

### Day 4: SQL window functions

- **Daily summary:** used `GROUP BY` to find the highest temperature of each day (168 hourly rows became 7).
- **CTEs:** split the query into named steps (`hourly`, `ranked`) so it reads top to bottom.
- **Window function:** used `ROW_NUMBER() OVER (PARTITION BY day ORDER BY temperature_2m DESC)` to rank the hours inside each day, then kept rank 1 to find the hottest hour of each day.

## Week 2 details

### Day 1: Dictionary methods and ranking functions

- **Python:** practised dictionary methods in `dict_methods.py`: reading, adding and updating key-value pairs, and looping over a dictionary.
- **SQL:** used `ROW_NUMBER`, `RANK` and `DENSE_RANK` in `ranking.sql` and compared how each one handles ties.

### Day 2: List comprehensions, API extraction and PARTITION BY

- **Python:** wrote list comprehensions in `comprehensions.py` to build and filter lists in one line.
- **API extraction:** requested data from an API with `requests` in `api_extract.py`.
- **SQL:** used `PARTITION BY` in `partition_by.sql` to calculate inside each group without collapsing the rows.

### Day 3: Error handling, data cleaning and CASE

- **Python:** used `try/except` in `try_except.py`, so errors are caught and handled instead of crashing the script.
- **pandas:** cleaned a dataset with pandas in `pandas_cleaning.py`.
- **SQL:** used `CASE WHEN` in `case_when.sql` to label rows by a condition.

### Day 4: File handling and GROUP BY / HAVING

- **Python:** read and wrote CSV and JSON files in `csv_json_files.py`.
- **SQL:** used `GROUP BY` to summarise rows and `HAVING` to filter the groups in `group_by_having.sql`.

### Day 5: pandas filtering and joins

- **pandas:** filtered rows and used `groupby` in `pandas_filter_groupby.py`.
- **SQL:** compared `INNER JOIN` and `LEFT JOIN` in `joins.sql` to see which rows each one keeps.

### Day 6: OOP and LAG / LEAD

- **Python:** wrote a `Student` class in `student_class.py`, with attributes and methods (OOP basics).
- **SQL:** used `LAG` and `LEAD` in `lag_lead.sql` to compare each row with the previous and next row.

## Tools

Python, pandas, requests, SQL, SQLite, Git, GitHub
