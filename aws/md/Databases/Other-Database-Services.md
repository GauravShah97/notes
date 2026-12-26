# Amazon Neptune
- Amazon Neptune is a fully managed graph database.
- It is highly available across 3 AZ, with up to 15 read replicas.
- **Use case**: A popular graph dataset would be a social network.

# Amazon Timestream
- Amazon Timestream is a fully managed, fast, scalable, serverless time series database.
- It has built-in time series analytics functions (helps you identify patterns in your data in near real-time).

# Amazon Managed Blockchain
- Amazon Managed Blockchain is a managed service to join public blockchain networks or create your own scalable private network.
- It is compatible with the frameworks Hyperledger Fabric & Ethereum.

> Exam tip: Graph data like social networks → **Neptune**. Time series like IoT metrics → **Timestream**. Blockchain networks → **Managed Blockchain**.

# DMS: Database Migration Service
- DMS helps quickly and securely migrate databases to AWS, and is resilient and self-healing.
- **Advantage**: The source database remains available during the migration.
- It supports both migration types:
  - **Homogeneous migrations**: e.g. Oracle to Oracle.
  - **Heterogeneous migrations**: e.g. Microsoft SQL Server to Aurora.

> Exam tip: Migrate a database while the source stays online, even to a different engine like SQL Server to Aurora → **DMS**.

Next Page: [Analytics Services](Analytics-Services.md)
