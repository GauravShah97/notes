# Writing Queries
Most query questions use four tools: grouping, subqueries, CTEs (Common Table Expressions) and window functions.

![The order in which the parts of a query are processed](../../diagrams/queries.svg)

# Why the order matters
- A query is written starting with `SELECT`, but is logically processed starting with `FROM`.
- So `WHERE` cannot use a total or a window function: neither has been worked out yet.

# Sample table
| id | name | department | salary |
|---|---|---|---|
| 1 | Asha | Engineering | 120 |
| 2 | Ravi | Engineering | 100 |
| 3 | Meena | Engineering | 100 |
| 4 | John | Sales | 90 |
| 5 | Sara | Sales | 70 |

# GROUP BY and HAVING
`GROUP BY` makes one row per group. `WHERE` filters rows before grouping, and `HAVING` filters groups after it.

```sql
SELECT department, COUNT(*) AS people, AVG(salary) AS average
FROM employees
WHERE salary > 80
GROUP BY department
HAVING COUNT(*) >= 2;
```

Result: only Engineering, with 3 people. Sales has one person left after `WHERE`.

# Subqueries
A query inside another query.

```sql
-- Earns more than the company average
SELECT name FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- Correlated: earns more than the average of their own department
SELECT name FROM employees e
WHERE salary > (SELECT AVG(salary) FROM employees WHERE department = e.department);
```

> Careful: `NOT IN` returns no rows if the subquery returns any NULL. Use `NOT EXISTS` instead.

# CTEs (Common Table Expressions)
A named temporary result, written with `WITH`, that makes a long query readable.

```sql
WITH department_average AS (
    SELECT department, AVG(salary) AS average
    FROM employees
    GROUP BY department
)
SELECT e.name, e.salary, d.average
FROM employees e
JOIN department_average d ON d.department = e.department;
```

A **recursive CTE** refers to itself, and is used for hierarchies and sequences.

```sql
WITH RECURSIVE numbers AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM numbers WHERE n < 5
)
SELECT n FROM numbers;
```

# Window functions
They calculate across related rows but keep every row, unlike `GROUP BY`.

```sql
SELECT name, department, salary,
       ROW_NUMBER() OVER w AS row_num,
       RANK()       OVER w AS rnk,
       DENSE_RANK() OVER w AS dense_rnk
FROM employees
WINDOW w AS (PARTITION BY department ORDER BY salary DESC);
```

| Function | Tied salaries | Engineering result |
|---|---|---|
| `ROW_NUMBER` | Get different numbers | 1, 2, 3 |
| `RANK` | Get the same number, then skip | 1, 2, 2 |
| `DENSE_RANK` | Get the same number, without skipping | 1, 2, 2 |

Other useful ones are `SUM() OVER` for running totals, and `LAG` and `LEAD` for the previous and next row.

# Common interview questions
```sql
-- Second highest salary
WITH ranked AS (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS r
    FROM employees
)
SELECT DISTINCT salary FROM ranked WHERE r = 2;

-- Top earner in each department
WITH ranked AS (
    SELECT name, department,
           RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS r
    FROM employees
)
SELECT name, department FROM ranked WHERE r = 1;

-- Duplicate values
SELECT email, COUNT(*) FROM users
GROUP BY email
HAVING COUNT(*) > 1;
```

# Practical applications
- Reports and dashboards.
- Leaderboards and top items per category.
- Running balances and comparing one month with the last.

# Design points to know
- **Versions**: CTEs and window functions need MySQL 8.0 or later.
- **Selected columns**: with `GROUP BY`, select only grouped columns and aggregates.
- **COUNT**: `COUNT(*)` counts rows, and `COUNT(column)` skips NULLs.

> Remember: Use `GROUP BY` to collapse rows, and a window function to keep them.
