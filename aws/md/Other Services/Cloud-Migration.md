# Cloud Migration Strategies: The 7Rs
## Retire
- Turn off things you don't need (maybe as a result of re-architecting).
- Helps with reducing the surface area for attacks (more security).
- Save cost, maybe up to ~10% to ~20%.
- Focus your attention on resources that must be maintained.

## Retain
- Do nothing for now (it's still a decision to make in a cloud migration).
- Security, data compliance, performance, unresolved dependencies
- No business value to migrate, mainframe or mid-range and non-x86 Unix apps.

## Relocate
- Move apps from on-premises to its cloud version.
- Move EC2 instances to a different VPC, AWS account or AWS Region.
- **Example**: transfer servers from VMware Software-Defined Data Center (SDDC) to VMware Cloud on AWS.

## Rehost ("lift and shift")
- Simple migrations by re-hosting on AWS (applications, databases, data, ...).
- Migrate machines (physical, virtual, another cloud) to the AWS Cloud.
- No cloud optimizations are done, the application is migrated as is.
- Could save as much as ~30% on cost.
- **Example**: migrate using AWS Application Migration Service.

## Replatform ("lift and reshape")
- **Example**: migrate your database to RDS.
- **Example**: migrate your application to Elastic Beanstalk.
- Not changing the core architecture, but leveraging some cloud optimizations.
- Save time and money by moving to a fully managed service or Serverless.

## Repurchase ("drop and shop")
- Moving to a different product while moving to the cloud.
- Often you move to a SaaS platform.
- Expensive in the short term, but quick to deploy.
- **Example**: CRM to Salesforce.com, HR to Workday, CMS to Drupal.

## Refactor / Re-architect
- Reimagining how the application is architected using cloud-native features.
- Driven by the need of the business to add features and improve scalability, performance, security, and agility.
- Move from a monolithic application to microservices.
- **Example**: move an application to Serverless architectures, use AWS S3.

> Exam tip: Move as is → **Rehost**. Move with small cloud optimisations, such as a database to RDS → **Replatform**. Switch to a SaaS product → **Repurchase**. Redesign as cloud-native → **Refactor**. Move VMware to VMware Cloud on AWS → **Relocate**. Keep for now → **Retain**. Switch it off → **Retire**.

# AWS Application Migration Service (MGN)
- A lift-and-shift (rehost) solution that simplifies migrating applications to AWS.
- Converts your physical, virtual, and cloud-based servers to run natively on AWS.
- Supports a wide range of platforms, operating systems, and databases.
- Minimal downtime, reduced costs.

![AWS Application Migration Service: continuous replication from a data center to low-cost staging instances, then cutover to production instances](../../diagrams/mgn-flow.svg)

# AWS Migration Evaluator
- Helps you build a data-driven business case for migration to AWS.
- Provides a clear baseline of what your organization is running today.
- Install the Agentless Collector to conduct broad-based discovery.
- Take a snapshot of the on-premises footprint, server dependencies, ...
- Analyze the current state, define the target state, then develop a migration plan.

![AWS Migration Evaluator: install the collector, gather or import data, review Quick Insights, and get a business case](../../diagrams/migration-evaluator.svg)

# AWS Migration Hub
- A central location to collect servers and applications inventory data for the assessment, planning, and tracking of migrations to AWS.
- Helps accelerate your migration to AWS, automate lift-and-shift.
- **AWS Migration Hub Orchestrator**: provides pre-built templates to save time and effort migrating enterprise apps (e.g., SAP, Microsoft SQL Server, ...).
- Supports migration status updates from Application Migration Service (MGN) and Database Migration Service (DMS).

![AWS Migration Hub: discover and group servers, right-size workloads, orchestrate migrations and incrementally refactor applications](../../diagrams/migration-hub.svg)

> Exam tip: Lift-and-shift servers → **MGN**. Build the business case for migrating → **Migration Evaluator**. Track all migrations in one place → **Migration Hub**.

Next Page: [DDoS Protection and Firewalls](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md)
