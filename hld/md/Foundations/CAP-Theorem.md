# CAP Theorem
The CAP theorem (Brewer's theorem) is about a distributed data system: when the network splits it (a **partition**), it cannot stay both fully **consistent** and fully **available**.

![Two nodes that can no longer reach each other](../../diagrams/cap.svg)

# The three properties
| Property | Meaning |
|---|---|
| **Consistency** | Every read gets the most recent write, or an error. |
| **Availability** | Every request to a working node gets a response. |
| **Partition tolerance** | The system keeps working when nodes cannot reach each other. |

# The choice during a partition
| Choice | Behavior | Examples | Use when |
|---|---|---|---|
| **CP** | Rejects some requests rather than serve stale data | HBase, ZooKeeper, MongoDB with majority concerns | Money, stock, locks |
| **AP** | Answers, possibly with old data, and catches up later | Cassandra, DynamoDB (default reads), CouchDB | Feeds, likes, recommendations |

# Design points to know
- **Not two of three**: partitions will happen in a distributed system, so the real choice is C or A while one lasts.
- **CA**: only possible where there is no partition to tolerate, such as a single-node database.
- **Tunable**: many databases let you choose per request.

# In AWS
- **DynamoDB**: reads are eventually consistent by default; ask for a strongly consistent read when you need the latest value.
- **In AWS notes**: [NoSQL Databases](../../../aws/html/databases/NoSQL-Databases.md).

# Related
- Database: [ACID, BASE and CAP](../../../db/html/overview/ACID-BASE-and-CAP.md)

> Remember: Choose per feature. One system can be CP for payments and AP for the product feed.
