# From Zero to Millions of Users
An application grows in steps. Each step removes the current bottleneck.

![A client going through a CDN and load balancer to servers, cache and database](../../diagrams/scaling.svg)

# The steps
| Step | Change | Problem it solves |
|---|---|---|
| 1 | One server runs the application and the database | Start simple |
| 2 | Separate application server and database server | Each can be sized and scaled alone |
| 3 | A [load balancer](Load-Balancer.md) and several application servers | One server is not enough, or fails |
| 4 | [Database replication](../Data/Database-Replication.md) | Read load and database failure |
| 5 | [Cache](Caching.md) with a TTL (Time To Live) | Repeated, costly database reads |
| 6 | [CDN](Content-Delivery-Network.md) | Static files served far from users |
| 7 | Several data centers, with users routed to the nearest | Distance and whole-site failure |
| 8 | [Message queue](../Reliability/Message-Queues.md) | Slow work such as email and notifications |
| 9 | [Database scaling](../Data/Database-Scaling.md) | Data and writes too big for one server |

# Design points to know
- **Stateless servers**: keep sessions outside the application server, so any server can take any request.
- **Data centers**: their databases must be kept in step, which brings consistency trade-offs.
- **One step at a time**: measure, then fix the actual bottleneck.

# In AWS
- **Steps 1 and 2**: EC2 for the application, RDS for the database.
- **Step 3**: Application Load Balancer with an Auto Scaling group.
- **Steps 4 and 5**: RDS read replicas and ElastiCache.
- **Steps 6 and 7**: CloudFront, and Route 53 to send users to the nearest Region.
- **Steps 8 and 9**: SQS, then Aurora or DynamoDB as data grows.

> Reference video: [Scaling from zero to millions of users](https://youtu.be/rExh5cPMZcI).
