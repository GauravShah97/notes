# What Protects Each Layer

- **Layers**: security is built in layers, from the account down to the instance.
- **Account**: IAM, Organizations SCPs, CloudTrail, GuardDuty.
- **VPC**: Network Firewall, VPC Endpoints, VPC Flow Logs.
- **Subnet**: Network ACL, route table.
- **EC2 instance**: Security Group, IAM role, Inspector, EBS encryption.

# AWS Shield
- Automatically protects your system from DDoS (Distributed Denial of Service) attacks. It works on Layer 3 and 4.

## AWS Shield Standard
- AWS Shield Standard protects your websites and applications against DDoS attacks, for all customers at no additional cost.
- It provides protection from attacks such as SYN/UDP floods, reflection attacks and other Layer 3/Layer 4 attacks.

## AWS Shield Advanced
- AWS Shield Advanced protects against more sophisticated attacks on Amazon EC2, Elastic Load Balancing (ELB), Amazon CloudFront, AWS Global Accelerator, and Route 53.
- Customers get 24/7 access to the AWS Shield Response Team (SRT).
- It is an optional DDoS mitigation service ($3,000 per month per organization).
- It provides protection against higher fees during usage spikes due to DDoS (i.e. any cost incurred during an attack is paid by AWS).

> Exam tip: DDoS protection free for everyone → **Shield Standard**. A 24/7 response team and protection from DDoS-driven costs → **Shield Advanced**.

# AWS Web Application Firewall (WAF)
- AWS WAF protects your web applications from common web exploits (Layer 7). It filters specific requests based on rules.
- WAF is deployed on Application Load Balancer, API Gateway, and CloudFront.
- To use WAF, we must define a Web ACL (Web Access Control List).

## Web ACL (Web Access Control List)
- Rules can include IP addresses, HTTP headers, HTTP body, or URI strings.
- Protects from common attacks: SQL injection and Cross-Site Scripting (XSS).
- Size constraints, geo-match (block countries).
- Rate-based rules (to count occurrences of events) for DDoS protection.

> Exam tip: Block SQL injection, cross-site scripting, or particular countries or IP addresses at Layer 7 → **WAF**. WAF runs on ALB, API Gateway and CloudFront, **not on NLB**.

# CloudFront and Route 53
- **Availability protection**: uses the global edge network.
- Combined with AWS Shield, provides attack mitigation at the edge.

![AWS Shield and WAF: Shield protects Route 53, CloudFront and the load balancer, WAF filters requests at CloudFront](../../diagrams/shield-waf-architecture.svg)

# AWS Network Firewall
- Protects your entire Amazon VPC.
- Provides Layer 3 to Layer 7 protection.
- You can inspect traffic in any direction:
  - VPC to VPC traffic.
  - Outbound to the internet.
  - Inbound from the internet.
  - To / from Direct Connect and Site-to-Site VPN.

![AWS Network Firewall inspects traffic between a VPC, the internet, a peered VPC and a corporate data centre](../../diagrams/network-firewall.svg)

# AWS Firewall Manager
- AWS Firewall Manager manages security rules in all accounts of an AWS Organization.
- **Security policy**: a common set of security rules:
  - VPC Security Groups for EC2, Application Load Balancer, etc.
  - WAF rules.
  - AWS Shield Advanced.
  - AWS Network Firewall.
- Rules are applied to new resources as they are created (good for compliance), across all current and future accounts in your Organization.

> Exam tip: Filter all traffic for a whole VPC → **Network Firewall**. Apply the same security rules across every account in an Organization → **Firewall Manager**.

Next Page: [Encryption and Certificates](Encryption-and-Certificates.md)
