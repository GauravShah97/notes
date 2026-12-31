# Wide-Column Databases
A wide-column database groups rows into partitions and spreads the partitions across many machines. Rows are sorted inside each partition.

![Partitions of chat messages spread across three nodes](../../diagrams/wide-column.svg)

# Why it exists
- To accept a very large stream of writes by adding more machines.
- To keep running when a machine or a data center fails.

```
CREATE TABLE messages (
  chat_id  uuid,
  sent_at  timestamp,
  sender   text,
  body     text,
  PRIMARY KEY (chat_id, sent_at)
) WITH CLUSTERING ORDER BY (sent_at DESC);
```

Here chat_id is the **partition key** (which node) and sent_at is the **clustering key** (order inside the partition).

# When to use it
- Write volume is huge and steady.
- Queries are few and known in advance.
- Data must be available in several regions.

# When to avoid it
- Queries are unplanned or need joins.
- You need multi-row transactions.
- The data fits comfortably on one server.

# Practical applications
- Chat message history.
- Activity feeds and event logs.
- IoT (Internet of Things) readings.

# Design points to know
- **One table per query**: the same data is often stored several times.
- **Partition size**: avoid partitions that grow for ever, for example by adding the month to the key.
- **No master node**: in Cassandra any node accepts requests.
- **Tunable consistency**: with 3 copies, writing to 2 and reading from 2 (QUORUM) means a read sees the latest successful write.

> Careful: A wide-column database is not the same as a columnar warehouse. Wide-column serves fast reads and writes by key; columnar storage serves analytics over whole columns.
