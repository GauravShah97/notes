# Indexes
An index is a separate, sorted structure that lets the database find rows without reading the whole table.

![An index leading straight to the matching rows of a table](../../diagrams/indexes.svg)

# Why it exists
- Without an index, every row is checked (a **full table scan**).
- With one, the database jumps to the matching rows.
- The price is extra storage, and every `INSERT`, `UPDATE` and `DELETE` must also update the index.

```sql
CREATE INDEX idx_orders_customer ON orders(customer_id);
```

# B-tree
Most indexes are **B-trees** (balanced trees). Values are kept in order, so a B-tree helps with:
- Equality: `customer_id = 5`.
- Ranges: `created_at > '2026-01-01'`.
- Sorting: `ORDER BY created_at`.
- Prefixes: `name LIKE 'Ash%'`.

# Clustered and secondary indexes
| | Clustered index | Secondary (non-clustered) index |
|---|---|---|
| Holds | The table rows themselves, in key order | The indexed values and a reference to the row |
| How many | One per table | Many |
| In MySQL (InnoDB) | The primary key | Stores the primary key value, then looks up the row |

> A long primary key makes every InnoDB secondary index bigger. A random one, such as a UUID, also makes inserts slower.

# Composite index
An index on several columns is sorted by the first, then the second, and so on.

```sql
CREATE INDEX idx_orders_customer_date ON orders(customer_id, created_at);
```

| Query filters on | Uses the index well? |
|---|---|
| `customer_id` | Yes |
| `customer_id` and `created_at` | Yes |
| `created_at` only | Usually no (MySQL can sometimes use a skip scan) |

This is the **leftmost prefix** rule. Put columns compared with `=` before columns compared by range.

# Covering index
An index that contains every column a query needs, so the table itself is not read. `EXPLAIN` in MySQL shows `Using index`.

```sql
SELECT created_at FROM orders WHERE customer_id = 5;
```

# Practical applications
- Looking up a user by email at login.
- Listing a customer's recent orders.
- Enforcing unique values.

# Other types
- **Unique index**: also stops duplicate values.
- **Full-text index**: searches words inside text.
- **Hash index**: equality only, no ranges or sorting.

# When an index is not used
- A function is applied to the column: `YEAR(order_date) = 2024`. Use a date range instead.
- The pattern starts with a wildcard: `LIKE '%shoe'`.
- The types do not match, such as a text column compared with a number.
- The column has few different values, so scanning is cheaper.

# Related
- HLD: [Database Scaling](../../../hld/html/data/Database-Scaling.md)
- HLD: [Database Replication](../../../hld/html/data/Database-Replication.md)

> Remember: Index for your real queries, then check with `EXPLAIN`.
