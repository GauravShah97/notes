# MySQL vs PostgreSQL vs Oracle
The concepts are the same in all three. These are the differences worth remembering.

# Syntax
| Task | MySQL | PostgreSQL | Oracle |
|---|---|---|---|
| Auto-generated ID | `AUTO_INCREMENT` | Identity column or `SERIAL` | Identity column or sequence |
| First 10 rows | `LIMIT 10` | `LIMIT 10` | `FETCH FIRST 10 ROWS ONLY` |
| Insert or update | `ON DUPLICATE KEY UPDATE` | `ON CONFLICT DO UPDATE` | `MERGE` |
| Join two strings | `CONCAT(a, b)` | `a \|\| b` | `a \|\| b` |
| Boolean type | `TINYINT(1)` | `BOOLEAN` | `NUMBER(1)`, or `BOOLEAN` from 23ai |
| Query plan | `EXPLAIN` | `EXPLAIN` | `EXPLAIN PLAN FOR` |
| Refresh statistics | `ANALYZE TABLE` | `ANALYZE` | `DBMS_STATS` package |

# Behavior
| Topic | MySQL | PostgreSQL | Oracle |
|---|---|---|---|
| `FULL JOIN` | Not supported | Supported | Supported |
| Rollback of `DROP` and `TRUNCATE` | No | Yes, inside a transaction | No |
| Materialized views | No | Yes | Yes |
| Default isolation level | Repeatable Read | Read Committed | Read Committed |
| Empty string | A value | A value | Treated as NULL |
| Table storage (default) | Ordered by primary key (InnoDB) | Unordered (heap) | Unordered (heap) |

> Remember: All three allow many NULL values in a single UNIQUE column. SQL Server allows only one.
