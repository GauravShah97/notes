# Disaster Recovery Strategies
- The four strategies run from the cheapest and slowest to recover to the most expensive and fastest to recover.

![Disaster recovery strategies: cost rises and recovery gets faster from Backup and Restore to Pilot Light, Warm Standby and Multi-Site / Hot-Site](../../diagrams/dr-strategies.svg)

## 1. Backup and Restore
- Back up the data from your corporate data center to AWS (e.g., to S3) and restore it when a disaster happens.
- Lowest cost, slowest recovery.

## 2. Pilot Light
- Only the core functions of the application are kept running in AWS.
- Ready to scale, but with minimal setup.

## 3. Warm Standby
- A full version of the application is running in AWS, but at minimum size.

## 4. Multi-Site / Hot-Site
- A full version of the application is running in AWS at full size.
- Highest cost, fastest recovery.

> Exam tip: Only the core, such as the database, is kept running → **Pilot Light**. The whole application runs at minimum size → **Warm Standby**. Cheapest and slowest → **Backup and Restore**. Most expensive and fastest → **Multi-Site**.

## Typical DR Setup for Cloud Deployments
- Run the application in multiple AZs of one Region (e.g., N. Virginia, us-east-1).
- Keep the same setup in a second Region (e.g., London, eu-west-2) and fail over to it if the first Region has a problem.

![Typical DR setup: an application in two AZs of N. Virginia with a failover to the same setup in London](../../diagrams/dr-region-failover.svg)

# AWS Elastic Disaster Recovery (DRS)
- AWS Elastic Disaster Recovery helps us quickly and easily recover physical, virtual, and cloud-based servers into AWS.
- **Example**: protect your most critical databases (including Oracle, MySQL, and SQL Server) and enterprise apps (SAP), protect your data from ransomware attacks, ...
- Continuous block-level replication for your servers.

> Exam tip: Continuous replication of servers so they can be recovered quickly into AWS → **Elastic Disaster Recovery (DRS)**.

# AWS Backup
- Fully managed service to centrally manage and automate backups across AWS services.
- On-demand and scheduled backups.
- Supports PITR (Point-in-Time Recovery).
- Retention periods, lifecycle management, backup policies, ...
- Cross-Region backup.
- Cross-account backup (using AWS Organizations).

> Exam tip: Central backup plans across many AWS services and accounts → **AWS Backup**.

# AWS Fault Injection Service (FIS)
- Formerly called AWS Fault Injection Simulator, the name older practice questions may use.
- A fully managed service for running fault injection experiments on AWS workloads.
- Based on Chaos Engineering: stressing an application by creating disruptive events (e.g., a sudden increase in CPU or memory), observing how the system responds, and implementing improvements.
- Helps you uncover hidden bugs and performance bottlenecks.
- Supports the following AWS services: EC2, ECS, EKS, RDS, ...
- Use pre-built templates that generate the desired disruptions.

> Exam tip: Test resilience by deliberately breaking things (chaos engineering) → **FIS**.

Next Page: [Cloud Migration](Cloud-Migration.md)
