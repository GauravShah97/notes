# Consolidated Billing
- When enabled, it provides you with:
  - **Combined Usage**: combine the usage across all AWS accounts in the AWS Organization to share the volume pricing, Reserved Instances and Savings Plans discounts.
  - **One Bill**: get one bill for all AWS accounts in the AWS Organization.
- The management account can turn off Reserved Instances discount sharing for any account in the AWS Organization, including itself.

## Tags
- Tags are used for organizing resources, for example EC2 instances, images, load balancers, security groups, RDS, VPC resources, Route 53 and IAM users.
- Resources created by CloudFormation are all tagged the same way.
- Tags provide free naming. Common tags are: Name, Environment, Team, etc.
- **AWS generated tags**: automatically applied to the resources you create. They start with the prefix `aws:` (e.g., `aws:createdBy`).
- **User-defined tags**: defined by the user. They start with the prefix `user:` (e.g., `user:product`).

## Resource Groups
- Tags can be used to create Resource Groups:
  - Create, maintain, and view a collection of resources that share common tags.
  - Manage these tags using the Tag Editor.

# Billing and Costing Tools
## Estimating costs in the cloud
### Pricing Calculator
- Estimate the cost for your solution architecture.
- Available at [calculator.aws](https://calculator.aws/).

## Tracking costs in the cloud
### 1. Billing Dashboard
- A high-level overview of your AWS costs, in the Billing and Cost Management console.
- It shows your spend so far this month, a forecast and your top services, and it is where you view your bills and pay invoices.

### 2. Cost Allocation Tags
- Use cost allocation tags to track your AWS costs on a detailed level.
- Tags have to be activated before they appear in your cost reports.

### 3. Cost and Usage Reports
- The AWS Cost & Usage Report contains the most comprehensive set of AWS cost and usage data available, including additional metadata about AWS services, pricing, and reservations (e.g., Amazon EC2 Reserved Instances (RIs)).
- It lists AWS usage for each service category used by an account and its IAM users in hourly or daily line items, as well as any tags that you have activated for cost allocation purposes.
- It can be integrated with Athena, Redshift or QuickSight.

### 4. Cost Explorer
- Cost Explorer helps you visualize, understand, and manage your AWS costs and usage over time.
- Create custom reports that analyze cost and usage data.
- Analyze your data at a high level (total costs and usage across all accounts), or at monthly, hourly or resource-level granularity.
- Choose an optimal Savings Plan (to lower prices on your bill).
- **Forecast usage**: predicts your future usage and costs based on your previous usage, up to 12 months ahead.

## Monitoring against cost plans
### 1. Billing Alarms in CloudWatch
- The billing data metric is stored in CloudWatch us-east-1.
- Billing data is for overall worldwide AWS costs.
- It is for actual cost, not for projected costs.
- Intended as a simple alarm (not as powerful as AWS Budgets).

### 2. Budgets
- Create a budget and send alarms when costs exceed the budget.
- 4 types of budgets: Usage, Cost, Reservation, Savings Plans.
- For Reserved Instances (RI), you can track utilization. It supports EC2, ElastiCache, RDS, Redshift.
- Up to 5 SNS notifications per budget.
- **Can filter by**: Service, Linked Account, Tag, Purchase Option, Instance Type, Region, Availability Zone, API Operation, etc.
- Same options as AWS Cost Explorer!

> Exam tip: Estimate costs before you build → **Pricing Calculator**. Analyse and forecast past costs → **Cost Explorer**. The most detailed cost data → **Cost and Usage Report**. Get alerted when cost or usage passes a limit → **Budgets**.

# AWS Cost Anomaly Detection
- Continuously monitors your cost and usage using ML (Machine Learning) to detect unusual spending.
- It learns your unique, historical spend patterns to detect one-time cost spikes and/or continuous cost increases (you don't need to define thresholds).
- Monitors AWS services, member accounts, cost allocation tags, or cost categories.
- Sends you an anomaly detection report with root-cause analysis.
- Get notified with individual alerts or daily/weekly summaries (using SNS).
- **Cost**: the service is free to use. Unlike AWS Shield Standard, it is not switched on for you automatically: you create a cost monitor and set up the alerts.

![AWS Cost Anomaly Detection: create a cost monitor, get alerted when unusual spend is detected, and analyze the root cause](../../diagrams/cost-anomaly.svg)

> Exam tip: Unusual spending spotted by machine learning, with no thresholds to set → **Cost Anomaly Detection**.

# AWS Service Quotas
- Notifies you when you're close to a service quota value threshold.
- Create CloudWatch Alarms on the Service Quotas console.
- Request a quota increase from AWS Service Quotas, or shut down resources before the limit is reached.
- **Example**: Lambda concurrent executions.

> Exam tip: Get alerted before you hit a service limit → **Service Quotas**.

# AWS Trusted Advisor
- No need to install anything: it is a high-level AWS account assessment.
- It analyzes your AWS accounts and provides recommendations in 6 categories: cost optimization, performance, security, fault tolerance, service limits, and operational excellence.
- **Business & Enterprise Support plans**: full set of checks, and programmatic access using the AWS Support API.

> Exam tip: Account-wide recommendations on cost, performance, security, fault tolerance and service limits → **Trusted Advisor**. The full set of checks needs **Business Support+** or higher.

Next Page: [Support Plans](Support-Plans.md)
