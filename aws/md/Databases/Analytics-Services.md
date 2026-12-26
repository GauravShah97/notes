# Redshift Overview
- Redshift is an OLAP (online analytical processing) service for analytics and data warehousing.
- It is based on PostgreSQL and loads data once every hour, not every second, hence it is not for OLTP (online transaction processing).
- Has a SQL interface for performing the queries.
- BI tools such as Amazon Quick Sight or Tableau integrate with it.

# Redshift Serverless
- Automatically provisions and scales the underlying data warehouse capacity.
- Run analytics workloads without managing data warehouse infrastructure.
- **Use cases**: Reporting, dashboarding applications, real-time analytics.

# Amazon EMR (Elastic MapReduce)
- EMR helps create Hadoop clusters (Big Data) to analyze and process vast amounts of data.
- The clusters can be made of hundreds of EC2 instances and support Apache Spark, HBase, Presto, Flink etc.
- EMR takes care of all the provisioning and configuration. Auto-scaling and integrated with Spot Instances.
- **Use cases**: data processing, machine learning, web indexing, big data.

# Amazon Athena
- Amazon Athena is a serverless query service to analyze data stored in Amazon S3.
- Athena uses standard SQL language to query the files and can use compressed or columnar data for cost savings.
- **Use cases**: Business intelligence / analytics / reporting, analyze & query VPC Flow Logs, ELB Logs, CloudTrail trails, etc.

> Exam tip: analyze data in S3 using serverless SQL, use Athena.

# Amazon Quick Sight
- Quick Sight is a serverless machine learning-powered business intelligence service to create interactive dashboards.
- **Use cases**: Business analytics, building visualizations, performing ad-hoc analysis, getting business insights using data.

# AWS Glue
- AWS Glue is a serverless managed extract, transform, and load (ETL) service.
- It is useful to prepare and transform data for analytics.

> Exam tip: Data warehouse and OLAP → **Redshift**. Hadoop or Spark clusters → **EMR**. SQL on files in S3 → **Athena**. Dashboards → **Quick Sight**. ETL → **Glue**.

Next Page: [Networking Basics](../VPC%20and%20Networking/Networking-Basics.md)
