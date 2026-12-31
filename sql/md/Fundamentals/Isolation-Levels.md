# Isolation Levels
The isolation level controls how much one transaction can see of another that runs at the same time. Stronger isolation is safer but allows less to happen in parallel.

![Two transactions reading and changing the same row](../../diagrams/isolation.svg)

# Why it exists
- Many transactions run at once, and full separation between them would be slow.

# Read problems
| Problem | What happens |
|---|---|
| **Dirty read** | You read a change that has not been committed, and may be rolled back. |
| **Non-repeatable read** | You read a row twice and its value has changed. |
| **Phantom read** | You run a query twice and new rows appear, or rows disappear. |

# The four levels
This is what the SQL standard allows at each level.

| Level | Dirty read | Non-repeatable read | Phantom read |
|---|---|---|---|
| Read Uncommitted | Possible | Possible | Possible |
| Read Committed | Prevented | Possible | Possible |
| Repeatable Read | Prevented | Prevented | Possible |
| Serializable | Prevented | Prevented | Prevented |

```sql
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT balance FROM accounts WHERE id = 1;
COMMIT;
```

# In real databases
- **MySQL (InnoDB)**: the default is Repeatable Read. Plain reads use one snapshot, so they do not see phantoms.
- **PostgreSQL**: the default is Read Committed. Read Uncommitted behaves the same as Read Committed.
- **Oracle**: offers Read Committed (the default) and Serializable.
- **Serializable**: a transaction may be blocked or fail, so be ready to retry it.

# Practical applications
- Money transfers and account balances.
- Stock levels and seat booking.
- Reports that must see one consistent snapshot.

# Lost update
Two transactions read a balance of 500. Each subtracts 100 and writes 400, so one withdrawal is lost.

```sql
START TRANSACTION;
SELECT balance FROM accounts WHERE id = 1 FOR UPDATE;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
COMMIT;
```

- **Pessimistic locking**: `FOR UPDATE` locks the row, so others wait.
- **Optimistic locking**: keep a version column, and update only if the version has not changed.
- **Atomic update**: `SET balance = balance - 100` in one statement avoids reading first.

# Related
- HLD: [Distributed Transactions](../../../hld/html/microservices/Distributed-Transactions.md)

> Remember: Use the default level unless you can name the problem you need to prevent.
