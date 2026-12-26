# Pricing Models in AWS
- AWS has 4 pricing models:
  - **Pay as you go**: pay for what you use, remain agile, responsive, meet scale demands.
  - **Save when you reserve**: minimize risks, predictably manage budgets, comply with long-term requirements.
    - Reservations are available for EC2 Reserved Instances, DynamoDB Reserved Capacity, ElastiCache Reserved Nodes, RDS Reserved Instances, Redshift Reserved Nodes.
  - **Pay less by using more**: volume-based discounts.
  - **Pay less as AWS grows**.

# Free Services & Free Plan in AWS
- With a new AWS account, you get up to $200 in credits.
- You choose between a Free Plan or a Paid Plan:
  - **Free Plan**: expires in 6 months or when credits are consumed (no charges).
  - **Paid Plan**: charged after you consume your credits.
- Both plans have access to Always Free services. They offer monthly free usage limits, for example:
  - **Lambda**: 1,000,000 requests/month and 400,000 GB-seconds compute/month.
  - **DynamoDB**: 25 GB of storage and 200M requests/month.

# Compute Pricing
## 1. EC2
- Only charged for what you use.
- Number of instances.
- **Instance configuration**: physical capacity, Region, OS and software, instance type, instance size.
- ELB running time and amount of data processed.
- Detailed monitoring.

### EC2 Instances Purchasing Options
- On-Demand, Reserved Instances, Spot Instances, Dedicated Hosts and Savings Plans change how EC2 is billed. See [EC2 Instances Purchasing Options](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md).

## 2. Lambda
- Pay per call.
- Pay per duration.

## 3. ECS
- **EC2 Launch Type Model**: no additional fees, you pay for the AWS resources stored and created in your application.

## 4. Fargate
- **Fargate Launch Type Model**: pay for vCPU and memory resources allocated to your applications in your containers.

# Storage Pricing
## S3
- **Number and size of objects**: price can be tiered (based on volume).
- Number and type of requests.
- Data transfer OUT of the S3 Region.
- S3 Transfer Acceleration.
- Lifecycle transitions.

### S3 Storage Class
- The storage class (Standard, Standard-IA, One Zone-IA, Intelligent-Tiering, Glacier, Glacier Deep Archive) also changes the price. See [S3 Storage Classes](../S3/S3-Storage-Classes.md).

## EFS
- Pay per use, with infrequent access and lifecycle rules. See [EFS](../EC2%20Instance%20Storage/EFS-and-FSx.md#efs-elastic-file-system).

## EBS
- Volume type (based on performance).
- Storage volume in GB per month provisioned.
- **IOPS**:
  - **General Purpose SSD**: included.
  - **Provisioned IOPS SSD**: provisioned amount in IOPS.
  - **Magnetic**: number of requests.
- **Snapshots**: added data cost per GB per month.
- **Data transfer**:
  - Outbound data transfer is tiered for volume discounts.
  - Inbound is free.

# Database Pricing
## RDS
- Per hour billing.
- **Database characteristics**: engine, size, memory class.
- **Purchase type**: On-demand, or Reserved instances (1 or 3 years) with optional up-front payment.
- **Backup storage**: there is no additional charge for backup storage up to 100% of your total database storage for a Region.
- Additional storage (per GB per month).
- Number of input and output requests per month.
- **Deployment type** (storage and I/O are variable): Single AZ or Multiple AZs.
- **Data transfer**:
  - Outbound data transfer is tiered for volume discounts.
  - Inbound is free.

# Content Delivery
## CloudFront
- Pricing is different across different geographic Regions.
- Aggregated for each edge location, then applied to your bill.
- Data Transfer Out (volume discount).
- Number of HTTP/HTTPS requests.

# Networking Costs in AWS per GB (Simplified)
- Use a private IP instead of a public IP for good savings and better network performance.
- Use the same AZ for maximum savings (at the cost of high availability).

![Networking costs per GB: traffic in is free, same-AZ private IP traffic is free, cross-AZ traffic costs about $0.01 over private IPs and $0.02 over public IPs, and inter-Region traffic costs about $0.02](../../diagrams/network-costs.svg)

> Exam tip: Data coming into AWS is free. Traffic between AZs or Regions costs money, and private IPs within one AZ cost the least.

# Savings Plans
- The full notes on Savings Plans are on the [EC2 Instances Purchasing Options](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#4-ec2-savings-plans) page.

# AWS Compute Optimizer
- Reduces costs and improves performance by recommending optimal AWS resources for your workloads.
- Helps you choose optimal configurations and right-size your workloads (over/under provisioned).
- Uses Machine Learning to analyze your resources' configurations and their utilization CloudWatch metrics.
- **Supported resources**: EC2 instances, EC2 Auto Scaling Groups, EBS volumes, Lambda functions.
- Lower your costs by up to ~25%.
- Recommendations can be exported to S3.

# AWS Right Sizing
- Right sizing is the process of matching instance types and sizes to your workload performance and capacity requirements at the lowest possible cost.
- Scaling up is easy, so always start small.

> Exam tip: Right-sizing recommendations for EC2, Auto Scaling groups, EBS and Lambda, using machine learning → **Compute Optimizer**. Start small, because scaling up is easy.

Next Page: [Billing and Costing](Billing-and-Costing.md)
