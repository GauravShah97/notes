# Optimizing Queries
Query optimization makes the database do less work for the same answer, which improves the performance of your database and application.

![A loop of measuring, changing and measuring again](../../diagrams/optimization.svg)

# Why it matters
- A slow query holds connections and locks, so it slows other requests too.

# Find the problem
Use `EXPLAIN` or `EXPLAIN ANALYZE` to see how the database executes a query: table scans, index usage and join types.

```sql
EXPLAIN SELECT * FROM orders WHERE customer_id = 5;
```

# Better queries
- **Avoid SELECT ***: fetch only the columns you need, to reduce data transfer and I/O.
- **Join on indexed columns**: and avoid joining tables you do not need.
- **Join order**: check that the plan starts from the smaller set of rows. The optimizer usually chooses this.
- **Limit large results**: paginate instead of fetching everything at once.
- **Keep columns bare**: a function around an indexed column stops the index being used.

```sql
-- Slow
SELECT * FROM orders WHERE YEAR(order_date) = 2024;

-- Better
SELECT id, total FROM orders
WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01'
LIMIT 50 OFFSET 100;
```

# Indexes
- Index columns used in `WHERE`, `JOIN`, `ORDER BY` and `GROUP BY`.
- Use composite indexes for filtering on several columns.
- Remove redundant or unused indexes and tables, since extra indexes slow down writes.
- See [Indexes](Indexes.md) for how they work.

# Table design
- **Data types**: smaller types mean faster reads and less memory, such as `TINYINT` instead of `INT`.
- **Large columns**: avoid overuse of `TEXT`, `BLOB` and very large `VARCHAR` columns.
- **Partitioning**: break large tables into smaller parts with `PARTITION BY`.
- **Denormalization**: can help read-heavy work, at the cost of more maintenance.

# Server side
- **Prepared statements**: parsed once and run many times. Parameters also prevent SQL injection.
- **Stored procedures**: save network round trips, but are not automatically faster.
- **Caching**: MySQL removed its query cache in version 8.0, so use application caching (such as Redis) or summary tables that you refresh.

# Maintenance in MySQL
`ANALYZE TABLE` updates statistics, and `OPTIMIZE TABLE` reclaims unused space.

```sql
ANALYZE TABLE users;
OPTIMIZE TABLE users;
```

# Related
- HLD: [Database Scaling](../../../hld/html/data/Database-Scaling.md)
- HLD: [Database Replication](../../../hld/html/data/Database-Replication.md)

> Remember: Measure first, change one thing, then measure again.
