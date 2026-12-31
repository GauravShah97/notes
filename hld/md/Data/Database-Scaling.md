# Database Scaling
Increasing a database's ability to handle more users, transactions and data.

![One bigger server compared with several servers holding parts of the data](../../diagrams/db-scaling.svg)

# Vertical and horizontal
| Aspect | Vertical (scale up) | Horizontal (scale out) |
|---|---|---|
| **How** | More CPU, RAM or storage on one server | More servers |
| **Good** | Simple, no design change | Much higher limit, better fault tolerance |
| **Weak** | Hardware limit, cost, single point of failure | Complex to run, consistency issues |

# Horizontal techniques
- **Sharding**: each server holds a part of the data. Scales writes and storage.
- **Replication**: copies of the data. Scales reads and adds fault tolerance.
- **Clustering**: servers that act as one unit.

# Design points to know
- **Shard key**: pick one that spreads load evenly and matches common queries.
- **Cross-shard work**: joins and transactions across shards are hard.
- **Order**: indexes, cache and replicas usually come before sharding.

# In AWS
- **Vertical**: a bigger RDS instance class.
- **Read scaling**: read replicas, or Aurora with several replicas.
- **Horizontal**: DynamoDB partitions data for you, so choose a partition key that spreads the load.
- **In AWS notes**: [Relational Databases](../../../aws/html/databases/Relational-Databases.md).

# Related
- Database: [Choosing a Database](../../../db/html/overview/Choosing-a-Database.md)
- SQL: [Indexes](../../../sql/html/performance/Indexes.md)
- SQL: [Optimizing Queries](../../../sql/html/performance/Query-Optimization.md)

> Remember: Horizontal scaling is preferred at very large scale, but it is not the first step.
