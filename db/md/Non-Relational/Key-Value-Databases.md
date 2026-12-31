# Key-Value Databases
A key-value database works like a very large map: you give it a key and it returns the value. It usually does not care what is inside the value.

![An application reading a cache before the database](../../diagrams/key-value.svg)

# Why it exists
- A lookup by key is the fastest and easiest operation to spread across machines.

```
SET session:9f2a "{userId: 42}" EX 1800
GET session:9f2a
INCR ratelimit:user:42
```

# Two common kinds
| Product | Where data lives | Typical role |
|---|---|---|
| Redis | Memory, with optional saving to disk | Cache and fast shared state |
| DynamoDB | Disk (SSD), managed by AWS | Main database at large scale |

# When to use it
- You always know the key.
- You need very low latency and very high traffic.
- Data is temporary and can expire.

# When to avoid it
- You need to search by the value or by many different fields.
- You need joins or reports.

# Practical applications
- Caching database results.
- Login sessions and shopping carts.
- Rate limiting and counters.
- Leaderboards, using Redis sorted sets.

# Design points to know
- **Cache-aside**: read the cache, on a miss read the database, then store the result.
- **TTL** (Time To Live): the key deletes itself after a set time.
- **Invalidation**: update or delete cached data when the source changes.
- **Eviction**: when memory is full, something is removed, often the LRU (Least Recently Used) key.
- **Hot key**: one very popular key can overload a single node.
- **Cache stampede**: many requests miss at once and all hit the database. Use a lock or staggered expiry.

# Related
- HLD: [Caching](../../../hld/html/traffic/Caching.md)
- HLD: [Distributed Caching](../../../hld/html/traffic/Distributed-Caching.md)

> Careful: A cache is a copy. Unless persistence and replication are set up for it, be ready to lose it and rebuild it.
