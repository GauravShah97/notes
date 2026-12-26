# Scalability
- Scalability is the ability to accommodate a larger load by making the hardware stronger (scale up) or by adding nodes (scale out).
- Scalability is linked to, but different from, High Availability.

# Elasticity
- Once a system is scalable, elasticity means that there will be some "auto-scaling" so that the system can scale based on the load. This is "cloud-friendly": pay-per-use, match demand, optimize costs.

# Agility
- Not related to scalability: it is a distractor.
- Agility implies new IT resources are only a click away, which means that you reduce the time to make those resources available to your developers from weeks to just minutes.

# Types of Scalability
| | Vertical Scalability (scale up) | Horizontal Scalability (scale out) |
|---|---|---|
| **What it means** | Increasing the size of the instance. | Increasing the number of instances / systems for your application. |
| **Typical use** | Very common for non-distributed systems, such as a database. | Implies distributed systems. Very common for web applications / modern applications. |
| **Note** | There's usually a limit to how much you can vertically scale (hardware limit). | It's easy to horizontally scale thanks to cloud offerings such as Amazon EC2. |

> Exam tip: Bigger instance → **vertical scaling** (scale up), common for databases. More instances → **horizontal scaling** (scale out).

# High Availability
- High availability usually goes hand in hand with horizontal scaling.
- High availability means running your application / system in at least 2 Availability Zones.
- The goal of high availability is to survive a data center loss (disaster).

> Exam tip: "Survive the loss of a data center" → **high availability** (at least 2 AZs). "Add and remove capacity automatically with load" → **elasticity** (Auto Scaling Group).

Next Page: [Load Balancers and Auto Scaling Groups](ELB-and-ASG.md)
