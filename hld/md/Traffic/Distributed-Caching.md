# Distributed Caching
Cached data is spread across several servers instead of one, for more capacity and fault tolerance.

![Application servers using a cache client to reach three cache nodes](../../diagrams/distributed-cache.svg)

# How it works
- **Distribution**: keys are spread with hashing, often [consistent hashing](Consistent-Hashing.md).
- **Routing**: the client library or a proxy chooses the node.
- **Eviction**: LRU (Least Recently Used) or TTL decides what is removed.

# Strategies
| Strategy | How it works | Good | Weak |
|---|---|---|---|
| **Cache-aside** (lazy loading) | The application reads the cache; on a miss it reads the database and fills the cache | Only used data is cached; still works if the cache is down | The first read is slow; data can go stale |
| **Read-through** | The cache itself loads from the database on a miss | Loading logic is out of the application; suits heavy reads | First read misses; the cached shape usually follows the database |
| **Write-around** | Write to the database and invalidate the cache | Keeps unread data out of the cache; used with a read strategy | The next read misses; writes fail if the database is down |
| **Write-through** | Write to the cache and the database before replying | Cache is fresh; more hits | Slower writes; the two writes are not atomic, so handle one failing |
| **Write-behind** (write-back) | Write to the cache, then to the database later, often through a queue | Fast writes; survives a short database outage | Data is lost if the cache fails before it is saved |

![Order of calls for cache-aside](../../diagrams/cache-aside.svg)

# Layouts
| Layout | Good | Weak |
|---|---|---|
| **Replicated**: every node has copies | Highly available | More memory, possible inconsistency |
| **Partitioned** (sharded): each node has part | Scales well | More complex; hot keys |

# Design points to know
- **Pre-warming**: load popular data before traffic arrives.
- **Combine strategies**: for example cache-aside for reads with write-around or write-through for writes.
- **Write-behind safety**: keep the TTL long enough that data is saved before it can expire.

# In AWS
- **ElastiCache** with Valkey or Redis OSS: shards for partitioning, replicas for availability.
- **DAX**: read-through and write-through for DynamoDB, with little code change.
- **Cache-aside** with ElastiCache is written in your application.
- **In AWS notes**: [Caching](../../../aws/html/databases/Caching.md).

# Related
- Database: [Key-Value Databases](../../../db/html/non-relational/Key-Value-Databases.md)

> Remember: Cache-aside is the usual starting point.
