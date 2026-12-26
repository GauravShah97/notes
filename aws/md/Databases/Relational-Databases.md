# Amazon Relational Database Service (RDS)
- RDS is a managed DB service for databases that use SQL as a query language.
- It allows you to create databases in the cloud that are managed by AWS.
- **Supported databases**: PostgreSQL, MySQL, MariaDB, Oracle, Microsoft SQL Server, IBM DB2, Aurora (AWS proprietary database).

# Amazon Aurora
- Aurora is a proprietary technology from AWS and supports PostgreSQL and MySQL databases.
- Aurora is "AWS cloud optimized" and claims:
  - 5x performance improvement over MySQL on RDS.
  - Over 3x the performance of PostgreSQL on RDS.
- Aurora storage automatically grows in increments of 10 GB, up to 128 TB.
- Aurora costs more than RDS (~20% more) but is more efficient.

# Amazon Aurora Serverless
- Automated database instantiation and auto-scaling based on actual usage.
- PostgreSQL and MySQL are both supported as Aurora Serverless DB.
- No capacity planning needed, hence least management overhead.
- Pay per second, can be more cost-effective.
- **Use cases**: good for infrequent, intermittent or unpredictable workloads.

> Exam tip: MySQL or PostgreSQL with the best performance on AWS → **Aurora**. Intermittent or unpredictable load with no capacity planning → **Aurora Serverless**.

# RDS Deployment Models
| Read Replicas | Multi-AZ | Multi-Region (Read Replicas) |
|---|---|---|
| Scale the read workload of your DB | Failover in case of AZ outage (high availability) | Disaster recovery in case of region issue |
| Can create up to 15 Read Replicas | Data is only read/written to the main database | Local performance for global reads |
| Data is only written to the main DB | Can only have 1 other AZ as failover | Replication cost |

> Exam tip: Scale reads → **Read Replicas**. Survive an AZ outage → **Multi-AZ**. Survive a Region outage → **cross-Region Read Replica**.

## Advantages of RDS over Deploying a DB on EC2
RDS is a managed service:
- **Provisioning and maintenance**: Automated provisioning, OS patching and maintenance windows for upgrades.
- **Backups**: Continuous backups and restore to a specific timestamp (Point in Time Restore).
- **Monitoring**: Monitoring dashboards.
- **Performance and scaling**: Read replicas for improved read performance, and scaling capability (vertical and horizontal).
- **Availability**: Multi-AZ setup for DR (Disaster Recovery).
- **Storage**: Storage backed by EBS.

**Caveat**: you can't SSH into your instances.

> Exam tip: The question needs SSH or OS access to the database server → run the database on **EC2**, because RDS doesn't allow SSH.

Next Page: [NoSQL Databases](NoSQL-Databases.md)
