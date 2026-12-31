# SQL Basics
A **Relational Database Management System** (**RDBMS**), such as MySQL, PostgreSQL or Oracle, stores data in tables. You work with it using SQL (Structured Query Language).

![An application sending SQL to a database and getting rows back](../../diagrams/sql-basics.svg)

> Examples use MySQL syntax. See [MySQL vs PostgreSQL vs Oracle](../Differences/MySQL-PostgreSQL-Oracle.md) for what changes. For when to choose a relational database, see the [Database Overview](../../../db/html/relational/Relational-Databases.md).

# Why it exists
- Data is organized into tables, and relationships are set up with primary keys and foreign keys.
- The ACID properties make transaction processing reliable.

# Core ideas
- **Table**: a collection of related data organized in rows and columns.
- **Schema**: the structure of the database, including tables, columns, data types and constraints.
- **Primary key**: a unique identifier for each row in a table.
- **Foreign key**: establishes a relationship between two tables.
- **Unique constraint**: ensures that a column has unique values.
- **Not null constraint**: ensures that a column cannot be NULL.

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE
);

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

# Data types
| Kind | MySQL | PostgreSQL | Oracle |
|---|---|---|---|
| **Numeric** | INT, BIGINT, DECIMAL, FLOAT, DOUBLE | INTEGER, BIGINT, NUMERIC, REAL, DOUBLE PRECISION | NUMBER, BINARY_FLOAT, BINARY_DOUBLE |
| **String and binary** | CHAR, VARCHAR, TEXT, BLOB | CHAR, VARCHAR, TEXT, BYTEA | CHAR, VARCHAR2, CLOB, BLOB |
| **Date and time** | DATE, TIME, DATETIME, TIMESTAMP | DATE, TIME, TIMESTAMP, TIMESTAMPTZ | DATE (includes the time), TIMESTAMP |
| **Boolean** | TINYINT(1) | BOOLEAN | NUMBER(1), or BOOLEAN from 23ai |

# Command groups
| Group | Commands | Purpose |
|---|---|---|
| **DDL** (Data Definition Language) | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | Define and change structures |
| **DML** (Data Manipulation Language) | `INSERT`, `UPDATE`, `DELETE`, `SELECT` | Work with the data in tables |
| **DCL** (Data Control Language) | `GRANT`, `REVOKE` | Manage access permissions |
| **TCL** (Transaction Control Language) | `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Manage transactions |

```sql
ALTER TABLE users ADD phone VARCHAR(20);

INSERT INTO users (name, email) VALUES ('Alice', 'alice@example.com');
UPDATE users SET email = 'alice123@example.com' WHERE name = 'Alice';
DELETE FROM users WHERE name = 'Alice';
SELECT * FROM users;

GRANT ALL PRIVILEGES ON my_database.* TO 'user1'@'localhost';
REVOKE SELECT ON my_database.* FROM 'user1'@'localhost';
```

# DELETE, TRUNCATE and DROP
| Command | Removes | Can be rolled back in MySQL |
|---|---|---|
| `DELETE` | Chosen rows | Yes, until the transaction is committed |
| `TRUNCATE` | All rows | No |
| `DROP` | The table itself | No |

A DELETE can be rolled back because the database keeps the old row versions (in MySQL, InnoDB keeps them in the **undo log**).

# Joins
| Join | Returns |
|---|---|
| `INNER JOIN` | Matching records from both tables. |
| `LEFT JOIN` | All records from the left table and matching records from the right. |
| `RIGHT JOIN` | All records from the right table and matching records from the left. |
| `FULL JOIN` | All records when there is a match in either table. |

```sql
SELECT orders.id, users.name
FROM orders
INNER JOIN users ON orders.user_id = users.id;
```

> Careful: MySQL does not support FULL JOIN. Combine a LEFT JOIN and a RIGHT JOIN with UNION to get the same result.

# Transactions and ACID
A transaction is a group of operations performed as one task against the database.

| Property | Ensures |
|---|---|
| **Atomicity** | Transactions are all or nothing. |
| **Consistency** | The database remains in a valid state. |
| **Isolation** | Transactions do not interfere with each other. |
| **Durability** | Committed data is permanently stored. |

```sql
START TRANSACTION;
UPDATE accounts SET balance = balance - 100 WHERE id = 'A';
UPDATE accounts SET balance = balance + 100 WHERE id = 'B';
COMMIT;      -- or ROLLBACK if either step fails
```

Each updated row stays locked until the transaction commits or rolls back.

# Practical applications
- Banking and payments.
- Orders and inventory.
- Business systems such as CRM (Customer Relationship Management).

> Remember: Try the queries online at [OneCompiler](https://onecompiler.com/mysql).
