# Database Replication
Keeping copies of a database on more than one server, for availability, read capacity and recovery.

![A primary taking writes and two replicas serving reads](../../diagrams/replication.svg)

# Why it exists
- **High availability**: another copy can take over.
- **Read scaling**: reads are spread across copies.
- **Disaster recovery**: a copy survives a failed server or site.
- **Geography**: data can sit closer to users.

# Primary and replica
The **primary** (master) takes all writes and records them in a log (the binary log in MySQL). **Replicas** (slaves) apply that log and serve reads. A replica can be promoted if the primary fails.

# Synchronous and asynchronous
| Kind | The primary replies | Trade-off |
|---|---|---|
| **Synchronous** | After the replica confirms | Little or no data loss, but slower writes |
| **Asynchronous** | Without waiting | Fast, but replicas can lag |

# Replication types in SQL Server
| Type | What it does | Used for |
|---|---|---|
| **Snapshot** | Copies the data as it is at one moment | Data that changes rarely, reporting |
| **Transactional** | Streams changes as they happen | Up-to-date copies |
| **Merge** | Allows changes on both sides and resolves conflicts | Mobile and distributed systems |

# Challenges
- **Replication lag**: a user may not see their own write on a replica.
- **Write bottleneck**: all writes still go to one primary.
- **Failover**: needs automation or manual action.
- **Storage**: every copy costs space.

# In AWS
- **RDS Multi-AZ** (one standby): synchronous copy for failover; the standby does not serve reads.
- **RDS read replicas**: asynchronous copies that serve reads.
- **Aurora replicas**: serve reads and can take over on failure.
- **In AWS notes**: [Relational Databases](../../../aws/html/databases/Relational-Databases.md).

# Related
- Database: [Choosing a Database](../../../db/html/overview/Choosing-a-Database.md)
- SQL: [Indexes](../../../sql/html/performance/Indexes.md)
- SQL: [Optimizing Queries](../../../sql/html/performance/Query-Optimization.md)

> Remember: Replication copies the same data. Sharding splits it.
