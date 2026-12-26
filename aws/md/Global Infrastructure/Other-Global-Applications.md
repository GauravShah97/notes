# AWS Outposts
- AWS Outposts are "server racks" that offer the same AWS infrastructure, services, APIs & tools to build your own applications on-premises just as in the cloud.
- AWS will set up and manage "Outposts Racks" within your on-premises infrastructure and you can start leveraging AWS services on-premises.
- You are responsible for the Outposts Rack physical security.

## Advantages of Outposts
- Low-latency access to on-premises systems.
- Local data processing.
- Data residency (for compliance).
- Easier migration from on-premises to the cloud.
- Fully managed service.
- **Some services that work on Outposts**: EC2, EBS, S3, EKS, ECS, RDS, EMR.

> Exam tip: Run AWS services in your own data center (data residency, low latency to on-premises systems) → **Outposts**. You're responsible for the rack's physical security.

# AWS Wavelength
- Wavelength Zones are infrastructure deployments embedded within the telecommunications providers' datacenters at the edge of the 5G networks.

## Advantages of Wavelength
- Ultra-low latency applications through 5G networks.
- Traffic doesn't leave the Communication Service Provider's (CSP) network.
- High-bandwidth and secure connection to the parent AWS Region.
- No additional charges or service agreements.

# AWS Local Zones
- Places AWS compute, storage, database, and other selected AWS services closer to end users to run latency-sensitive applications.
- Good for latency-sensitive applications.

> Exam tip: Ultra-low latency over 5G networks → **Wavelength**. AWS services closer to users in a specific city → **Local Zones**.

Next Page: [Deploying and Managing Infrastructure at Scale](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md)
