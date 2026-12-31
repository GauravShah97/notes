# Load Balancers
- Load balancers are servers that forward internet traffic to multiple servers (EC2 instances) downstream.
- They expose a single point of access (DNS) to your application.
- Seamlessly handle failures of downstream instances.
- Do regular health checks on your instances.
- Provide SSL (Secure Sockets Layer) termination (HTTPS) for your websites.
- High availability across zones.

# Elastic Load Balancer
- An ELB (Elastic Load Balancer) is a managed load balancer:
  - AWS guarantees that it will be working.
  - AWS takes care of upgrades, maintenance and high availability.
  - AWS provides only a few configuration knobs.
- It costs less to set up your own load balancer, but it will take a lot more effort on your end (maintenance, integrations).

There are 4 kinds of load balancers offered by AWS:

| Load Balancer | Layer | Protocols | Key features |
|---|---|---|---|
| **Application Load Balancer (ALB)** | Layer 7 | HTTP / HTTPS / gRPC only | HTTP routing features, static DNS (URL). |
| **Network Load Balancer (NLB)** | Layer 4 | TCP / UDP | Ultra-high performance: millions of requests per second. Static IP through Elastic IP. |
| **Gateway Load Balancer (GWLB)** | Layer 3 | GENEVE protocol on IP packets | Routes traffic to firewalls that you manage on EC2 instances, intrusion detection. |
| **Classic Load Balancer** | Layer 4 & 7 | N/A | Retired in 2023. |

> Exam tip: HTTP or HTTPS routing (Layer 7) → **ALB**. Extreme performance, TCP or UDP, or a static IP → **NLB**. Sending traffic through third-party firewalls or intrusion detection → **GWLB**.

# Auto Scaling Group
- An Auto Scaling Group (ASG) implements elasticity for your application, across multiple AZs.
- In real life, the load on your websites and applications can change. The goal of an ASG is to:
  - Scale out (add EC2 instances) to match an increased load.
  - Scale in (remove EC2 instances) to match a decreased load.
  - Ensure we have a minimum and a maximum number of machines running.
  - Automatically register new instances to a load balancer.
  - Replace unhealthy instances.
- **Cost savings**: only run at an optimal capacity (principle of the cloud).

## Auto Scaling Group in AWS With Load Balancer
![Auto Scaling Group with a load balancer: web traffic is spread across running instances, and more instances are added or removed as the load changes](../../diagrams/asg-load-balancer.svg)

# Auto Scaling Groups: Scaling Strategies
## 1. Manual Scaling
- Update the size of an ASG manually.

## 2. Dynamic Scaling
- Respond to changing demand.

### i. Simple / Step Scaling
- When a CloudWatch alarm is triggered (example CPU > 70%), then add 2 units.
- When a CloudWatch alarm is triggered (example CPU < 30%), then remove 1.

### ii. Target Tracking Scaling
- **Example**: I want the average ASG CPU to stay at ~40%.

### iii. Scheduled Scaling
- Anticipate a scaling based on known usage patterns.
- **Example**: increase the min. capacity to 10 at 5 pm on Fridays.

### iv. Predictive Scaling
- Uses Machine Learning to predict future traffic ahead of time.
- Automatically provisions the right number of EC2 instances in advance.
- Useful when your load has predictable time-based patterns.

> Exam tip: Known peak at a fixed time → **Scheduled scaling**. Keep a metric like CPU at a target value → **Target tracking**. Learn the traffic pattern and scale ahead of time → **Predictive scaling**.

Next Page: [Other Compute Options](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md)

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)
