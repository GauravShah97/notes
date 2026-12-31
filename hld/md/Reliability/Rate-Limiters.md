# Rate Limiters
Rate limiting controls how many requests a user or system can make in a period.

![A token bucket refilled at a steady rate and spent by requests](../../diagrams/rate-limiter.svg)

# Why it exists
- Protects services from overload and abuse.
- Shares capacity fairly between clients.

# Algorithms
| Algorithm | How it works | Good | Weak |
|---|---|---|---|
| **Fixed window counter** | Counts requests in each fixed period | Simple | Bursts at the edge of two windows |
| **Sliding window log** | Keeps a timestamp per request and drops old ones | Accurate and smooth | Uses a lot of memory |
| **Sliding window counter** | Weighs the previous window with the current one | Smoother than fixed, little memory | An approximation |
| **Leaky bucket** | Queues requests and processes them at a fixed rate | Steady output | Delays requests; drops them when full |
| **Token bucket** | Tokens are added at a fixed rate; each request spends one | Allows short bursts within a limit | Must track tokens |

# Which to choose
- **API limits**: token bucket, or fixed window for simplicity.
- **Traffic shaping**: leaky bucket.
- **Smoother limits**: sliding window counter.

# Design points to know
- **Response**: return 429 Too Many Requests, ideally with a Retry-After header.
- **Shared counters**: with several servers, keep them in a store such as Redis.
- **Where**: often at the API gateway.

# In AWS
- **API Gateway**: throttling with a token bucket, per API, stage or client (usage plans).
- **AWS WAF**: rate-based rules, for example to limit requests from one IP address.

# Related
- API: [HTTP Status Codes](../../../api/html/request-and-response/HTTP-Status-Codes.md)
- API: [REST](../../../api/html/request-and-response/REST.md)

> Remember: Token bucket is the common default.
