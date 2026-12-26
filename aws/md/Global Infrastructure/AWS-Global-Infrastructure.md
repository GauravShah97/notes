# Why make a global application?
- A global application is an application deployed in multiple geographies.

## Global AWS Infrastructure
- **Regions**: For deploying applications and infrastructure.
- **Availability Zones**: Made of multiple data centers.
- **Edge Locations (Points of Presence)**: For content delivery as close as possible to users.
- **Extensions of the Region**: Local Zones, Wavelength Zones and Outposts bring AWS services closer to users or into your own data center.

## Advantages
### Decreased Latency
- Latency is the time it takes for a network packet to reach a server.
- It takes time for a packet from Asia to reach the US.
- Deploy your applications closer to your users to decrease latency and get a better experience.

### Disaster Recovery (DR)
- If an AWS region goes down (earthquake, storms, power shutdown, politics)…
- You can fail over to another region and have your application still working.
- A DR plan is important to increase the availability of your application.

### Attack Protection
- Distributed global infrastructure is harder to attack.

# Global Applications Architecture

| Parameter | Single Region, Single AZ | Single Region, Multi AZ | Multi Region, Active-Passive | Multi Region, Active-Active |
|---|---|---|---|---|
| **Availability** | Low | High | High | High |
| **Latency (Read)** | **Local**: Low<br>**Global**: High | **Local**: Low<br>**Global**: High | Low | Low |
| **Latency (Write)** | **Local**: Low<br>**Global**: High | **Local**: Low<br>**Global**: High | High | Low |
| **Setup Difficulty** | Very Low | Low | High | Very High |

Next Page: [Global Applications](Global-Applications.md)
