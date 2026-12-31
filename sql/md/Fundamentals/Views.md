# Views
A **view** is a virtual table defined by a query. It does not store data, and runs the query every time you access it.

![A view reading from two tables when it is queried](../../diagrams/views.svg)

# Why it exists
- It simplifies complex queries.
- It keeps business logic in one place for reuse.

```sql
CREATE VIEW employee_summary AS
SELECT e.name, d.department_name
FROM employees e
JOIN departments d ON e.department_id = d.id;

SELECT * FROM employee_summary;
```

# When to use it
- You want cleaner queries without duplicating data.
- You want to show some columns or rows and hide the rest.
- You need a logical abstraction, not a performance boost.

# When to avoid it
- The query is slow: a view is only a shortcut and does not make it faster.
- Views are built on other views, which hides how much work a query does.

# Views vs denormalization
| Feature | Views | Denormalization |
|---|---|---|
| **Data storage** | No (virtual) | Yes (physical) |
| **Performance** | No real improvement | Can improve reads |
| **Data freshness** | Always up to date | May become stale |
| **Write overhead** | None | Redundant data must be synced |
| **Use case** | Simplify query logic | Optimize read-heavy workloads |
| **Risk of inconsistency** | None | Yes, if not synced properly |
| **Maintenance** | Easy | Harder |
| **Indexing** | Not on a plain view | Like any regular table |

# Related
- HLD: [CQRS](../../../hld/html/microservices/CQRS.md)

> Remember: PostgreSQL and Oracle also have **materialized views**, which store the result and must be refreshed.
