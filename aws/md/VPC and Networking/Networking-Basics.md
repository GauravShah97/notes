# IP Addresses in AWS

## IPv4: Internet Protocol version 4 (4.3 Billion Addresses)
- **Public IPv4**: can be used on the Internet.
- EC2 instance gets a new public IP address every time you stop then start it (default behavior).
- **Private IPv4**: can be used on private networks (LAN) such as internal AWS networking (e.g., 192.168.1.1).
- Private IPv4 is fixed for EC2 instances even if you start/stop them.
- **Public IPv4 Pricing**: all public IPv4 on AWS will be charged $0.005 per hour (including EIP), about $3.65 a month per address.
  - EC2 free tier gives 750 hours a month of public IPv4 for 12 months.
- **Elastic IP**: allows you to attach a fixed public IPv4 address to an EC2 instance (see Elastic IP below).

## IPv6: Internet Protocol version 6 (3.4 × 10^38 Addresses)
- Every IP address is public in AWS (no private range).
- IPv6 is free of cost. Example: 2001:db8:3333:4444:cccc:dddd:eeee:ffff
  - IPv6 "free" refers to the addresses only. Data transfer and other resources are still billed.

# VPC and Related Components Overview

![The public instance talks to the Internet Gateway in both directions. The private instance sends outbound traffic to the NAT Gateway, which forwards it through the Internet Gateway. Each subnet's route table sets those next hops.](../../diagrams/vpc-overview.svg)

## Virtual Private Cloud (VPC)
- VPC is a private network to deploy your resources (regional resource).

### VPC CIDR Range
- VPC CIDR Range is the range of IP addresses that are allowed within the VPC (e.g., 10.0.0.0/16).
- 10.0.0.0/16 means 65,536 addresses. A smaller number after the slash means a bigger range, and VPC sizes run from /16 to /28.

## Subnets
- Subnets allow you to partition your network inside your VPC (Availability Zone resource).

Subnets are of 2 types:

### Public subnet
- Public subnet is a subnet that is accessible from the internet.
- A subnet is "public" because its route table has a route to the Internet Gateway. Without that route it's private.

### Private subnet
- A private subnet is a subnet that is not accessible from the internet.
- Instances in a private subnet might still need to connect to the internet, for example to get updates installed. This is what NAT (Network Address Translation) is used for (see below).

## Internet Gateways
- Internet Gateway helps connect the resources in the public subnet with the internet.

## NAT (Network Address Translation) Gateways and NAT Instances
- NAT Gateways and NAT Instances allow the instances in your private subnets to access the internet while remaining private.
- A NAT Gateway is an AWS-managed service whereas a NAT Instance is a self-managed service.
- A NAT Gateway sits in a public subnet and needs an Elastic IP.

### Internet access from private subnets
We create the following routes:
1. From the private subnet to NAT Gateways and NAT Instances.
2. From NAT Gateways and NAT Instances to Internet Gateways.

Once these 2 routes are set up, the instances in the private subnet can access the internet (outbound only). The internet cannot start a connection to them.

> Exam tip: Instances in a private subnet need outbound internet (for updates) but must not be reachable from the internet → **NAT Gateway** in a public subnet. AWS manages a NAT Gateway; you manage a NAT Instance yourself.

## Elastic IP
- Elastic IP (EIP) is an AWS service that gives you a fixed public IPv4 address which you can attach to an EC2 instance.
- Without it, an EC2 instance gets a new public IP address every time you stop then start it.
- It stays yours until you release it, and you can remap it to another instance.
- It is charged $0.005 per hour, whether or not it's attached.
- By default, you can have 5 Elastic IPs per Region (you can ask AWS to increase this).
- A NAT Gateway needs an Elastic IP.
- Usually avoided: a better option is a random public IP with a DNS name, or a load balancer.

> Exam tip: A fixed public IPv4 address that survives stop and start → **Elastic IP**. Every public IPv4 address is billed by the hour, attached or not.

# Ways In and Out of a VPC

- **Internet**: Internet Gateway (in and out), NAT Gateway (outbound only).
- **AWS services**: Gateway endpoint (S3, DynamoDB), Interface endpoint (most other services).
- **Other VPCs**: VPC Peering (one to one), Transit Gateway (hub for many).
- **On-premises and remote users**: Site-to-Site VPN, Direct Connect, Client VPN.

Next Page: [Route Tables, NACL and Security Groups](Route-Tables-NACL-and-Security-Groups.md)

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)
