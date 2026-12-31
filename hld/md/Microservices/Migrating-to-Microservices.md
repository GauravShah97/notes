# Migrating to Microservices
Moving from a monolith means deciding how to split it (**decomposition**) and how to move without a big rewrite (the **strangler** pattern).

![A gateway sending some requests to the monolith and others to new services](../../diagrams/strangler.svg)

# Patterns that help
| Pattern | Solves |
|---|---|
| **Decomposition** | Where to cut the system |
| **Strangler** | Replacing it piece by piece |
| [Database per service](../Data/Database-per-Service.md) | Who owns the data |
| [Saga](Distributed-Transactions.md) | Transactions across services |
| [CQRS](CQRS.md) | Separating reads and writes |

# Decomposition
- **By business capability**: services such as payment, order and shipping. Follows how the organization works.
- **By subdomain**: uses DDD (Domain-Driven Design) bounded contexts (core, supporting and generic domains). Suits large, complex domains.

# Strangler pattern
1. **Identify** parts to extract, starting with loosely coupled ones.
2. **Add a proxy** (API gateway) that routes each request to the monolith or a new service.
3. **Replace gradually**, moving data with techniques such as replication or events.
4. **Retire** the monolith when nothing uses it.

# Benefits
- **Less risk** than rewriting everything at once.
- **Continuity**: the system keeps working during the move.
- **Gradual improvement** and less technical debt.

# In AWS
- **Strangler facade**: API Gateway or an Application Load Balancer routes each path to the old or new system.
- **Moving data**: Database Migration Service (DMS).
- **In AWS notes**: [Cloud Migration](../../../aws/html/other-services/Cloud-Migration.md).

> Remember: The client keeps calling the same address while things change behind the gateway.
