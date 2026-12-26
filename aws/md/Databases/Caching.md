# Amazon ElastiCache
- ElastiCache is a managed service that provides managed Redis, Valkey or Memcached.
- It helps reduce load off databases for read-intensive workloads.

# DynamoDB Accelerator (DAX)
- DAX is a fully managed in-memory cache for DynamoDB.
- DAX gives a 10x performance improvement, from single-digit millisecond latency to microsecond latency.

> Exam tip: Take read load off a database with an in-memory cache (Redis, Valkey, Memcached) → **ElastiCache**. A cache only for DynamoDB, with microsecond reads → **DAX**.

Next Page: [Other Database Services](Other-Database-Services.md)
