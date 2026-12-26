# EC2 Instances Purchasing Options

# 1. EC2 On Demand
- On-Demand Instances are recommended for short-term and uninterrupted workloads, where you can't predict how the application will behave.
- On-Demand Instances have the highest cost but require no upfront payment and no long-term commitment.
- You pay for what you use:
  - **Linux or Windows**: billing per second, after the first minute.
  - **All other operating systems**: billing per hour.

# 2. Reserved Instances
- Reserved Instances allow us to reserve specific instance attributes (Instance Type, Region, Tenancy, OS) for long workloads.
- They are recommended for steady-state usage applications (think database).
- They have a few scope, reservation and payment options:
  - **Reservation Period**: 1 year (+discount) or 3 years (+++discount).
  - **Payment Options**: No Upfront (+), Partial Upfront (++), All Upfront (+++).
  - **Scope**: Region wide or AZ wide.
- You can buy and sell in the Reserved Instance Marketplace if you don't need them anymore.

# 3. Convertible Reserved Instances
- Convertible Reserved Instances allow us to change the EC2 instance type, instance family, OS, scope and tenancy for long workloads with flexible instances.

# 4. EC2 Savings Plans
- EC2 Savings Plans get a discount based on long-term usage (up to ~72%, same as RIs).
- Here, we commit to a certain type of usage (e.g., $10/hour for 1 or 3 years).
- Any usage beyond the EC2 Savings Plan is billed at the On-Demand price.
- An EC2 Instance Savings Plan is locked to a specific instance family & AWS Region (e.g., M5 in us-east-1).
- **Flexible across**: Instance Size (e.g., m5.xlarge, m5.2xlarge), OS (e.g., Linux, Windows) and Tenancy (Host, Dedicated, Default).
- The easiest way to set up long-term commitments on AWS.
- Set up from the AWS Cost Explorer console.

## Types of Savings Plans
- **EC2 Instance Savings Plan**: up to ~72% discount compared to On-Demand.
  - Commit to usage of individual instance families in a Region (e.g., C5 or M5).
  - Regardless of AZ, size (m5.xl to m5.4xl), OS (Linux/Windows) or tenancy.
  - All upfront, partial upfront, no upfront.
- **Compute Savings Plan**: up to ~66% discount compared to On-Demand.
  - Regardless of family, Region, size, OS, tenancy or compute option.
  - **Compute options**: EC2, Fargate, Lambda.
- **Machine Learning Savings Plan**: SageMaker, ...

# 5. EC2 Spot Instances
- Spot Instances are the MOST cost-efficient instances in AWS. You can get a discount of up to ~90% compared to On-Demand.
- Spot Instances are not suitable for critical jobs or databases, as they are instances that you can "lose" at any point in time if your max price is less than the current spot price.
- Spot Instances are useful for workloads that are resilient to failure:
  - Batch jobs
  - Data analysis
  - Image processing
  - Any distributed workloads
  - Workloads with a flexible start and end time

# 6. EC2 Dedicated Hosts
- EC2 Dedicated Hosts provide us a physical server with EC2 instance capacity fully dedicated to your use.
- It is the most expensive option but is useful for software that has a complicated licensing model, Bring Your Own License (BYOL), or for companies that have strong regulatory or compliance needs.
- **Purchasing Options**:
  - **On-demand**: pay per second for the active Dedicated Host.
  - **Reserved**: 1 or 3 years (No Upfront, Partial Upfront, All Upfront).

# 7. Dedicated Instances
- Dedicated Instances run on hardware that's dedicated to you.
- They may share hardware with other instances in the same account.
- You have no control over instance placement (the instance can move hardware after Stop / Start).

# 8. EC2 Capacity Reservations
- Capacity Reservations reserve On-Demand instance capacity in a specific AZ for any duration.
- You always have access to EC2 capacity when you need it.
- There is no time commitment (create or cancel anytime) and no billing discounts.
- Combine them with Regional Reserved Instances and Savings Plans to benefit from billing discounts.
- You're charged at the On-Demand rate whether you run instances or not.
- They are suitable for short-term, uninterrupted workloads that need to be in a specific AZ.

# Cost Comparison
Most expensive to cheapest, for the same instance. Prices are per hour for one instance.

| Option | Approx. price per hour | Note |
|---|---|---|
| **Dedicated Hosts (On-Demand)** | ~$10.64 for the whole host | You pay for the entire physical server, so it is the most expensive overall. |
| **Dedicated Instances** | Above On-Demand | The On-Demand price plus a dedicated-hardware charge. |
| **On-Demand** | ~$0.101 | The baseline. |
| **Capacity Reservations** | ~$0.101 | Same as On-Demand, charged whether you run instances or not. |
| **Convertible Reserved Instance (1 year)** | ~$0.074 (No Upfront) to ~$0.069 (All Upfront) | The same price as a 1-year Compute Savings Plan. |
| **Standard Reserved Instance (1 year)** | ~$0.067 (No Upfront) to ~$0.062 (All Upfront) | The same price as a 1-year EC2 Instance Savings Plan. |
| **Convertible Reserved Instance (3 years)** | ~$0.051 (No Upfront) to ~$0.046 (All Upfront) | |
| **Standard Reserved Instance (3 years)** | ~$0.046 (No Upfront) to ~$0.040 (All Upfront) | The same price as a 3-year EC2 Instance Savings Plan. |
| **Spot Instances** | ~$0.035 to ~$0.048 (average ~$0.041) | ~60% off On-Demand, but the instance can be taken away. The price moves, so it can overlap with the 3-year options. |

- **Dedicated Host Reservation**: 3 years All Upfront is ~60% off the Dedicated Host On-Demand price.
- **For reference only**: these are approximate values for one example (m7i.large, Linux, US East (N. Virginia), checked in December 2026). Real prices vary by instance type, Region and operating system, and AWS changes them over time. Check the AWS pricing pages for current prices.

> Exam tip: Steady usage for 1 or 3 years → **Reserved Instances or Savings Plans**. Cheapest, and the job can be interrupted → **Spot**. Bring your own licence or strict compliance → **Dedicated Hosts**. Guaranteed capacity in one AZ with no commitment → **Capacity Reservations**.

Next Page: [EC2 Security](EC2-Security.md)
