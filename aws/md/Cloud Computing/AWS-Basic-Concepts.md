# AWS
AWS is a public cloud provider.

# AWS Regions
- AWS has Regions all around the world. A region is a cluster of data centers located somewhere.
- Most AWS services are region-scoped.

> Exam tip: Choosing a Region depends on compliance (data residency), latency (closeness to users), which services are available, and pricing.

# AWS Availability Zones
Each region has many availability zones (usually 3, min is 3, max is 6). Example:
- ap-southeast-2a
- ap-southeast-2b
- ap-southeast-2c

Each availability zone (AZ):
- Is one or more discrete data centers with redundant power, networking, and connectivity.
- They're separate from each other, so that they're isolated from disasters.
- They're connected with high bandwidth, ultra-low latency networking.

# AWS Points of Presence (Edge Locations)
- Amazon has 400+ Points of Presence (400+ Edge Locations & 10+ Regional Caches) in 90+ cities across 40+ countries.
- Content is delivered to end users with lower latency.

# Shared Responsibility Model
![The customer is responsible for security in the cloud, and AWS is responsible for security of the cloud.](../../diagrams/shared-responsibility.svg)

## AWS responsibility: Security "of" the Cloud
- Protecting the infrastructure (hardware, software, facilities, and networking) that runs all the AWS services.
- Managed services like S3, DynamoDB, RDS, etc.

## Customer responsibility: Security "in" the Cloud
- For an EC2 instance, the customer is responsible for management of the guest OS (including security patches and updates), firewall and network configuration, and IAM.
- Encrypting application data.

## Shared controls
- Patch Management, Configuration Management, Awareness and Training.

> Exam tip: Patching the guest OS on EC2 → **customer**. Patching the database OS on RDS, or the physical hosts → **AWS**.

# AWS Acceptable Use Policy
- No Illegal, Harmful, or Offensive Use or Content.
- No Security Violations.
- No Network Abuse.
- No E-Mail or Other Message Abuse.

Next Page: [Identity and Access Management](../IAM/Identity-and-Access-Management.md)
