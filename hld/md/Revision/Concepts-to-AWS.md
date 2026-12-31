# HLD Concepts and AWS Services
Design with the concept first, then name the service that provides it.

![A design concept mapped to an AWS service](../../diagrams/concept-aws.svg)

# The map
| Concept | AWS services |
|---|---|
| [Load balancing](../Traffic/Load-Balancer.md) | Elastic Load Balancing (ALB, NLB, GWLB) |
| [Automatic scaling](../Traffic/Scaling-to-Millions.md) | Auto Scaling groups |
| [Reverse proxy and API gateway](../Traffic/Proxy-Server.md) | CloudFront, ALB, API Gateway |
| [CDN](../Traffic/Content-Delivery-Network.md) | CloudFront |
| [DNS and routing users](../Traffic/Scaling-to-Millions.md) | Route 53 |
| [Caching](../Traffic/Caching.md) | ElastiCache, DAX |
| [Database replication](../Data/Database-Replication.md) | RDS Multi-AZ, read replicas, Aurora replicas |
| [Horizontal database scaling](../Data/Database-Scaling.md) | DynamoDB |
| [Failover across Regions](../Reliability/High-Availability.md) | Route 53 failover, DynamoDB global tables |
| [Rate limiting](../Reliability/Rate-Limiters.md) | API Gateway throttling, AWS WAF |
| [Idempotency store](../Reliability/Idempotent-APIs.md) | DynamoDB conditional writes |
| [Queue](../Reliability/Message-Queues.md) | SQS |
| [Publish and subscribe](../Reliability/Message-Queues.md) | SNS, EventBridge |
| [Event stream](../Reliability/Message-Queues.md) | Kinesis Data Streams, MSK |
| [Containers and functions](../Foundations/Monolith-and-Microservices.md) | ECS, EKS, Lambda |
| [Saga orchestration](../Microservices/Distributed-Transactions.md) | Step Functions |
| [Read model for CQRS](../Microservices/CQRS.md) | DynamoDB Streams, Lambda, OpenSearch Service |

# Choosing between similar services
| Choice | Pick the first when | Pick the second when |
|---|---|---|
| ALB or NLB | You route HTTP by path or host | You need TCP or UDP, or static IP addresses |
| SQS or SNS | One consumer processes each message | Every subscriber needs a copy |
| SQS or Kinesis | Messages are tasks, removed when done | Consumers need to replay the data |
| RDS or DynamoDB | You need joins and flexible queries | Access is by key at very large scale |
| Multi-AZ or read replica | You need failover | You need more read capacity |
| CloudFront or ElastiCache | Content is served to users from the edge | Your application reuses data close to it |

> In an interview, say the concept, then the service, then why.
