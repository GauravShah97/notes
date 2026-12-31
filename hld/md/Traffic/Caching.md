# Caching
Caching keeps a copy of frequently used data in a faster place, so it does not have to be fetched from the slower source each time.

![A request path from client through load balancer and application server to cache and database](../../diagrams/caching.svg)

# Why it exists
- Faster responses and a better experience.
- Less load on databases and external services.
- Handles more traffic.
- Cached data can still be served if the source is briefly down.

# Types of caching
| Type | Example |
|---|---|
| **In-memory** | Redis, Memcached |
| **Database** | Buffer pool, cached query results |
| **CDN** | Cloudflare, Akamai |
| **Application** | Computed results kept inside the application |
| **Browser** | Site files stored on the user's device |

# When to avoid it
- Data changes very often, such as live stock prices.
- Strong consistency is required, such as bank balances.
- Keeping the cache correct costs more than it saves.

# Expiry and TTL
TTL (Time To Live), usually in seconds, is how long an entry stays valid. It limits staleness and stops the cache growing forever.

| Data | Typical TTL | Why |
|---|---|---|
| User sessions | 15 minutes to 1 hour | Users stay active for a while |
| Product catalog | 5 to 30 minutes | Changes rarely |
| News and feeds | 30 seconds to 5 minutes | Changes often |
| Stock prices | Under 1 second, or none | Must be live |
| API responses | 10 seconds to 1 hour | Depends on freshness needed |
| DNS records | 1 to 24 hours | Rarely changes |

# In AWS
- **ElastiCache**: managed Valkey, Redis OSS or Memcached.
- **DAX** (DynamoDB Accelerator): a cache made for DynamoDB.
- **CloudFront**: caching at the edge.
- **In AWS notes**: [Caching](../../../aws/html/databases/Caching.md).

# Related
- Database: [Key-Value Databases](../../../db/html/non-relational/Key-Value-Databases.md)

> See [Distributed Caching](Distributed-Caching.md) for the read and write strategies.
