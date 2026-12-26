# DynamoDB
- DynamoDB is fully managed and highly available with replication across 3 AZ, i.e. it is a distributed "serverless" database.
- It scales to massive workloads and can handle millions of requests per second, trillions of rows, 100s of TB of storage.
- Fast and consistent in performance (single-digit millisecond latency, low latency retrieval).

## Data stored in DynamoDB
- DynamoDB is a key/value database.
- The primary key is made of a Partition Key and, optionally, a Sort Key.
- The value is an object with attributes.

> Exam tip: Serverless NoSQL key-value database with single-digit millisecond latency → **DynamoDB**.

# DynamoDB: Global Tables
- Global tables make a DynamoDB table accessible with low latency in multiple regions.
- Global tables follow the Active-Active replication architecture (read/write to any AWS Region).

> Exam tip: Low-latency reads **and writes** in several Regions → **DynamoDB Global Tables** (active-active).

# Amazon DocumentDB (with MongoDB compatibility)
- DocumentDB is the "AWS implementation" of MongoDB (just like Aurora is an "AWS implementation" of PostgreSQL / MySQL).
- Fully managed, DocumentDB is highly available with replication across 3 AZ, and its storage automatically grows in increments of 10 GB.
- DocumentDB automatically scales to workloads with millions of requests per second.

> Exam tip: A MongoDB workload on AWS → **DocumentDB**.

Next Page: [Caching](Caching.md)
