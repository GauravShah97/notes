# Need for Database

- Storing data on disk (EFS, EBS, EC2 Instance Store, S3) can have its limits.
- Sometimes, you want to store data in a database…
- You can structure the data and build indexes to efficiently query / search through the data.
- You define relationships between your datasets.
- Databases are optimized for a purpose and come with different features, shapes and constraints.

# 1. Relational Databases
- [Relational databases](Relational-Databases.md) have a fixed schema with links between them. We can use the SQL language to perform queries / lookups.
- This contains services like [Amazon RDS](Relational-Databases.md#amazon-relational-database-service-rds), [Amazon Aurora](Relational-Databases.md#amazon-aurora) and [Amazon Aurora Serverless](Relational-Databases.md#amazon-aurora-serverless).

# 2. NoSQL Databases (non-SQL / non-relational databases)
[NoSQL databases](NoSQL-Databases.md) have flexible schemas for building modern applications.

This contains services like [DynamoDB](NoSQL-Databases.md#dynamodb), [DynamoDB Global Tables](NoSQL-Databases.md#dynamodb-global-tables) and [Amazon DocumentDB](NoSQL-Databases.md#amazon-documentdb-with-mongodb-compatibility).

# 3. Caching
This contains services like [Amazon ElastiCache](Caching.md#amazon-elasticache) and [DynamoDB Accelerator (DAX)](Caching.md#dynamodb-accelerator-dax).

# 4. Other Database Services
This contains services like [Amazon Neptune](Other-Database-Services.md#amazon-neptune), [Amazon Timestream](Other-Database-Services.md#amazon-timestream), [Amazon Managed Blockchain](Other-Database-Services.md#amazon-managed-blockchain) and [DMS (Database Migration Service)](Other-Database-Services.md#dms-database-migration-service).

# 5. Analytics Services
This contains services like [Redshift](Analytics-Services.md#redshift-overview), [Redshift Serverless](Analytics-Services.md#redshift-serverless), [Amazon EMR (Elastic MapReduce)](Analytics-Services.md#amazon-emr-elastic-mapreduce), [Amazon Athena](Analytics-Services.md#amazon-athena), [Amazon Quick Sight](Analytics-Services.md#amazon-quick-sight) and [AWS Glue](Analytics-Services.md#aws-glue).

Next Page: [Relational Databases](Relational-Databases.md)
