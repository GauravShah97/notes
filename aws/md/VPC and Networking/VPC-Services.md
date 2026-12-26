# VPC Flow Logs
- VPC Flow Logs capture information about all the IP traffic going into your interfaces/services, at 3 levels:
  - VPC Flow Logs
  - Subnet Flow Logs
  - Elastic Network Interface Flow Logs
- VPC Flow Logs help to monitor & troubleshoot connectivity issues. Example:
  - Subnets to internet
  - Subnets to subnets
  - Internet to subnets
- They capture network information from AWS managed interfaces too: ElastiCache, ELB, RDS, Aurora, etc…
- VPC Flow Logs data can go to S3, CloudWatch Logs, and Amazon Data Firehose (Kinesis).

> Exam tip: Troubleshoot connectivity, or see which traffic was accepted or rejected → **VPC Flow Logs**.

# VPC Peering
- VPC Peering helps connect two VPCs privately using the AWS network.
- VPC Peering makes them behave as if they were in the same network.
- Must not have overlapping CIDR (IP address range).
- We can peer VPCs in the same account or different accounts, in the same region or different regions.
- A VPC Peering connection is not transitive (must be established for each pair of VPCs that need to communicate with one another).

![Three VPCs with different CIDR ranges, each pair connected by its own peering connection.](../../diagrams/vpc-peering.svg)

> Exam tip: Connect two VPCs privately → **VPC Peering**. Their CIDR ranges must not overlap, and peering is **not transitive**.

# VPC Endpoints
- VPC Endpoints allow you to connect to AWS services using a private network instead of the public www network.
- This gives you enhanced security and lower latency to access AWS services.

VPC Endpoints have 2 types:
1. **Gateway endpoint**: Supports S3 & DynamoDB only.
2. **Interface endpoint**: Supports most of the services (including S3 & DynamoDB).

![A gateway endpoint serves S3 and DynamoDB, and an interface endpoint serves most other AWS services, all over the AWS private network.](../../diagrams/vpc-endpoints.svg)

> Exam tip: Reach S3 or DynamoDB from a private subnet without going over the internet → **Gateway endpoint**. Most other AWS services → **Interface endpoint**.

# AWS PrivateLink (VPC Endpoint Services)
- PrivateLink allows you to connect a service running within your VPC to other VPCs directly and privately.
- Does not require VPC peering, internet gateway, NAT, route tables, etc.
- AWS PrivateLink is the most secure & scalable way to expose a service to 1000s of VPCs.
- It requires a Network Load Balancer (service VPC) and an Elastic Network Interface (customer VPC).

![A Network Load Balancer in the service VPC is linked privately to an Elastic Network Interface in the customer VPC.](../../diagrams/privatelink.svg)

> Exam tip: Expose your own service privately to thousands of other VPCs → **PrivateLink**.

Next Page: [Hybrid Cloud Connection](Hybrid-Cloud-Connection.md)
