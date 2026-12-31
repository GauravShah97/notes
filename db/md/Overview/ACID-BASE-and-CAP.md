# ACID, BASE and CAP
These three ideas describe what a database promises about correctness and availability. They explain most of the differences between database types.

# ACID
A **transaction** is a group of changes treated as one unit.

| Property | Meaning | Money transfer example |
|---|---|---|
| Atomicity | All changes happen, or none do. | Money never leaves one account without reaching the other. |
| Consistency | The data obeys its rules before and after. | A balance cannot go below the allowed limit. |
| Isolation | Concurrent transactions do not see each other's half-done work. | Two withdrawals cannot both spend the same money. |
| Durability | Committed changes survive a crash. | A confirmed transfer is still there after a restart. |

# BASE
BASE (Basically Available, Soft state, Eventually consistent) is the looser approach used by many distributed databases.
- **Basically available**: the system keeps answering, even if some nodes are down.
- **Soft state**: copies may differ for a while.
- **Eventually consistent**: if writes stop, all copies end up the same.

# CAP theorem

![A network partition forces a choice between consistency and availability](../../diagrams/cap.svg)

A distributed database replicates data across nodes. When the network between them breaks (a **partition**), it must choose:

| Choice | What happens during a partition | Suits |
|---|---|---|
| Consistency (CP) | Some requests are refused, so nobody reads stale data. | Payments, stock levels, unique usernames |
| Availability (AP) | Every node answers, but answers may be stale. | Likes, view counts, product reviews |

> Careful: CAP is not "pick any two of three". Partitions will happen, so the real choice is between C and A while one lasts. When there is no partition, the trade-off is between consistency and latency.

# Scaling words
- **Vertical scaling**: a bigger machine.
- **Horizontal scaling**: more machines.
- **Replication**: the same data on several nodes, for availability and more reads.
- **Sharding** (partitioning): different data on different nodes, for more writes and storage.
- **Replication lag**: the delay before a copy shows a new write.

# Related
- HLD: [CAP Theorem](../../../hld/html/foundations/CAP-Theorem.md)
- HLD: [Distributed Transactions](../../../hld/html/microservices/Distributed-Transactions.md)

> Remember: Many databases now let you tune this per request, and many NoSQL databases support transactions. Check the exact guarantee instead of judging by the category.
