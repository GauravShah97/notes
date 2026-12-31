# Relational Databases
A relational database stores data in tables with a fixed schema. Rows are linked by keys, and you query them with SQL (Structured Query Language).

![Customer and order tables linked by a key](../../diagrams/relational.svg)

# Why it exists
- Each fact is stored once, so it cannot disagree with itself.
- You can ask new questions later, without redesigning the data.

# Core ideas
- **Primary key**: identifies a row.
- **Foreign key**: points to a row in another table.
- **Join**: combines rows from several tables.
- **Index**: a sorted structure that makes lookups fast, and writes a little slower.
- **Constraint**: a rule the database enforces, such as unique or not null.
- **Normalization**: splitting data so that nothing is repeated.

```
SELECT c.name, SUM(o.total)
FROM customers c
JOIN orders o ON o.customer_id = c.id
GROUP BY c.name;
```

# When to use it
- Data is structured and the entities are related.
- Correctness matters: money, stock, bookings.
- You need varied or unplanned queries.
- As the default when you are unsure.

# When to avoid it
- Write volume is more than one primary server can take.
- Every record has a very different shape.
- The only operation is fetching by key with very low latency.

# Practical applications
- Banking and payments.
- E-commerce orders and inventory.
- CRM (Customer Relationship Management) and ERP (Enterprise Resource Planning) systems.

# How it scales
1. Add indexes and fix slow queries.
2. Use a bigger server.
3. Cache frequent reads.
4. Add read replicas.
5. Partition large tables.
6. Shard across servers, as a last resort.

# Design points to know
- **Isolation levels**: Read Committed, Repeatable Read and Serializable trade speed for safety.
- **Composite index**: an index on (customer_id, created_at) helps filtering by customer, but not by date alone in most cases.
- **N+1 queries**: one query for a list, then one more per item. Use a join or a batch.
- **Connection pool**: reuse connections, because opening them is costly.

> Remember: Examples are PostgreSQL, MySQL, Oracle and SQL Server. PostgreSQL also handles JSON, full-text search and vectors, which is often enough on its own.

> For SQL commands, keys, normalization, views and query optimization, see [Relational Databases (SQL)](../../../sql/html/fundamentals/SQL-Basics.md).
