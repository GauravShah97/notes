# CQRS
Command Query Responsibility Segregation separates the model that **writes** data from the model that **reads** it.

![Write APIs sending commands to a write database that feeds a read database by events](../../diagrams/cqrs.svg)

# How it works
- **Commands** create, update and delete. They apply the business rules.
- **Queries** only read, from data shaped for reading, such as denormalized views.
- **Events** (for example OrderCreated) update the read side, usually asynchronously.

# Why it exists
- Reads and writes scale separately.
- Reads are fast with precomputed data.
- Each side can use a different database.
- Writes can have stricter validation and permissions.

# When to avoid it
- Simple create, read, update and delete applications.
- Users must see their change immediately and you cannot handle the delay.

# Design points to know
- **Eventual consistency**: the read side lags behind.
- **Event sourcing**: storing events as the source of truth. Some CQRS designs use it, but it is not required.

# In AWS
- **Write side**: DynamoDB or Aurora.
- **Events**: DynamoDB Streams with Lambda. To feed OpenSearch, an OpenSearch Ingestion pipeline can read the changes without your own code.
- **Read side**: OpenSearch Service for search, or a separate table shaped for queries.

# Related
- Database: [Search Engines](../../../db/html/non-relational/Search-Engines.md)
- SQL: [Views](../../../sql/html/fundamentals/Views.md)

> Remember: Separate the models first. Separate databases only if needed.
