# Shared Database or Database per Service
Microservices can use one database for all services, or give each service its own.

![Services sharing one database compared with services that each own one](../../diagrams/db-per-service.svg)

# Comparison
| Aspect | Shared database | Database per service |
|---|---|---|
| **Consistency** | Easy, one place | Harder: events or sagas |
| **Transactions** | Simple | Cannot span services directly |
| **Queries and reports** | One query | Combine through APIs, events or a warehouse |
| **Coupling** | Tight: a schema change affects many services | Loose: each evolves alone |
| **Scaling** | One bottleneck | Each scales alone |
| **Failure** | One outage stops everything | Isolated |
| **Technology** | One for all | Each chooses |
| **Operations** | Fewer databases | More backups, monitoring and skills |
| **Latency** | Join in the database | Several network calls |

# When to share
- Strong consistency and shared transactions are essential.
- The system is small, or still close to a monolith.
- Reporting needs one unified data set.

# When to separate
- Services must scale and release independently.
- Services have different data needs.
- Rules require data to be isolated.

# Middle ground
- One server with a **separate schema** per service.
- **Events** to share changes without sharing tables.
- [CQRS](../Microservices/CQRS.md) to separate heavy reads.

# In AWS
- **One data store per service**: RDS or Aurora for relational data, DynamoDB for key-value and document data.
- **Sharing changes**: publish events through EventBridge or SNS instead of reading another service's tables.
- **In AWS notes**: [Databases](../../../aws/html/databases/Databases.md).

> Remember: The point of a database per service is that no other service touches its tables.
