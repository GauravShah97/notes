# High Availability
Keeping a system working when parts of it fail, by having spare capacity ready.

![An active and passive pair next to two active nodes behind a load balancer](../../diagrams/high-availability.svg)

# Two architectures
| Aspect | Active-passive | Active-active |
|---|---|---|
| **Who works** | One node; the other waits | All nodes |
| **On failure** | The passive node takes over (failover) | The others keep serving |
| **Downtime** | Brief, during failover | Very little |
| **Resource use** | Low | High |
| **Complexity** | Simple | Complex |
| **Data conflicts** | Unlikely | Possible |

# When to use active-passive
- You want simple availability and low risk of conflicting data.
- Database primary and replica, backup servers, disaster recovery.

# When to use active-active
- You need scale and very little downtime.
- Web servers behind a load balancer, and databases such as Cassandra, or CockroachDB with its similar **multi-active** design.

# Design points to know
- **Unsynchronized data** can be lost when a passive node takes over.
- **Health checks** and a clustering tool drive failover.
- **Availability targets**: 99.9% allows about 8.8 hours of downtime a year, and 99.99% about 53 minutes.

# In AWS
- **Across Availability Zones**: a load balancer with an Auto Scaling group, and RDS Multi-AZ.
- **Active-passive across Regions**: Route 53 failover routing.
- **Active-active across Regions**: DynamoDB global tables.
- **In AWS notes**: [Disaster Recovery](../../../aws/html/other-services/Disaster-Recovery.md).

> Remember: Remove every single point of failure, including the load balancer.
