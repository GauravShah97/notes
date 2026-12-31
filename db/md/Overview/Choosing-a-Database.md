# Choosing a Database
There is no best database. Each one is built to make some questions cheap to answer, and pays for that somewhere else.

# Relational and non-relational
| Feature | Relational (SQL: Structured Query Language) | Non-relational (NoSQL: Not only SQL) |
|---|---|---|
| **Structure** | Tables with rows and columns | Several models: key-value, document, wide-column (column-family), graph |
| **Schema** | Fixed (strict) | Flexible (dynamic) |
| **Scaling** | Mainly vertical (a bigger server); read replicas and sharding are possible | Mainly horizontal (more servers) |
| **Data integrity** | Strong: ACID (Atomicity, Consistency, Isolation, Durability) | Often BASE, favoring availability; many also offer ACID transactions |
| **Use cases** | Complex queries, structured data, financial transactions | Big data, real-time analytics, content management, IoT (Internet of Things) |
| **Examples** | MySQL, PostgreSQL, Oracle, SQL Server | MongoDB, Cassandra, Redis, Firebase |
| **When to use** | Consistency and relationships matter, as in **banking or enterprise applications**. | Data varies in shape, or needs large scale and high speed, as in **social media or big data processing**. |

# The types
| Type | Stores data as | Best for | Examples |
|---|---|---|---|
| **Relational** | Tables with rows and columns | Transactions, complex joins | PostgreSQL, MySQL |
| **Document** | JSON-like documents | Flexible, nested data | MongoDB |
| **Key-value** | A key pointing to a value | Caching, sessions, very fast lookups | Redis, DynamoDB |
| **Wide-column** | Rows with flexible columns, spread across many machines | Huge write volumes | Cassandra, HBase |
| **Graph** | Nodes and relationships | Social networks, fraud detection, recommendations | Neo4j |
| **Search engine** | Inverted index (word to documents) | Full-text search, log search | Elasticsearch, OpenSearch |
| **Time-series** | Values stamped with time | Metrics, monitoring, sensors | InfluxDB, TimescaleDB |
| **Vector** | Numeric embeddings | Similarity search for AI applications | Pinecone, pgvector (a PostgreSQL extension) |
| **Data warehouse** (columnar) | Data organized by column | Analytics over very large datasets | Redshift, Snowflake, BigQuery |

# How to choose
| Your need | Start with |
|---|---|
| Orders, payments, bookings, anything that must stay correct | [Relational](../Relational/Relational-Databases.md) |
| Each record has a different shape and is read as a whole | [Document](../Non-Relational/Document-Databases.md) |
| Fetch one thing by its ID, extremely fast | [Key-value](../Non-Relational/Key-Value-Databases.md) |
| Enormous write volume with known queries | [Wide-column](../Non-Relational/Wide-Column-Databases.md) |
| Questions about chains of connections | [Graph](../Non-Relational/Graph-Databases.md) |
| Users type words and expect ranked results | [Search engine](../Non-Relational/Search-Engines.md) |
| Measurements arriving over time | [Time-series](../Specialized/Time-Series-Databases.md) |
| Find items with a similar meaning | [Vector](../Specialized/Vector-Databases.md) |
| Reports across years of data | [Data warehouse](../Specialized/Data-Warehouses.md) |

# Questions to ask first
- **Access patterns**: what will be read and written, and by which field?
- **Correctness**: what breaks if a read is a few seconds old?
- **Scale**: how much data and how many requests, now and in a few years?
- **Relationships**: how often must data from different entities be combined?
- **Operations**: who will run, back up and upgrade it?

# Real systems mix them
An online shop might use:
- **PostgreSQL**: customers, orders and payments.
- **Redis**: sessions, carts and cached product pages.
- **Elasticsearch**: product search.
- **Warehouse**: monthly sales reports.

Using several databases for different jobs is called **polyglot persistence**. One database is the **source of truth**, and the others hold copies that can be rebuilt from it.

# Related
- HLD: [Database Scaling](../../../hld/html/data/Database-Scaling.md)
- HLD: [Database Replication](../../../hld/html/data/Database-Replication.md)

> Remember: Start with a relational database unless you can name the requirement it cannot meet. Every extra database is one more thing to run and keep in step.
