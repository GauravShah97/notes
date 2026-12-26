# Route 53: Global DNS
- Domain Name System (DNS) is a collection of rules and records which helps clients understand how to reach a server through URLs.
- Route 53 is a managed DNS.

## Route 53 Routing Policies and Advantages
| Routing Policy | Advantages |
|---|---|
| **Simple Routing Policy** | It's a simple routing policy with no health checks. |
| **Weighted Routing Policy** | Great to control the percentage of traffic sent to each resource. |
| **Latency Routing Policy** | Great to route users to the closest deployment with least latency. |
| **Failover Routing Policy** | Great for disaster recovery strategies. |

> Exam tip: Split traffic by percentage → **Weighted**. Send users to the lowest-latency Region → **Latency**. Disaster recovery using health checks → **Failover**.

# CloudFront: Global Content Delivery Network (CDN)
- Caches the content at the edge and improves read performance and user experience.
- Hundreds of Points of Presence globally (edge locations, caches).
- DDoS protection (because it is worldwide), integration with Shield and AWS Web Application Firewall.

## CloudFront Origins
- S3 bucket
- VPC Origin
- Custom HTTP

# S3 Transfer Acceleration
- S3 Transfer Acceleration increases transfer speed by transferring the file to an AWS edge location, which will forward the data to the S3 bucket in the target region.

> Exam tip: Speed up uploads to a bucket in a faraway Region → **S3 Transfer Acceleration**.

# AWS Global Accelerator
- Improves global application availability and performance using the AWS global network.
- Leverages the AWS internal network to optimize the route to your application (~60% improvement).

## CloudFront vs S3 Cross Region Replication
| CloudFront | S3 Cross Region Replication |
|---|---|
| Global Edge network | Must be set up for each region you want replication to happen |
| Files are cached for a TTL (maybe a day) | Files are updated in near real-time |
| | Read only |
| Great for static content that must be available everywhere | Great for dynamic content that needs to be available at low-latency in few regions |

> Exam tip: Cache static content at edge locations worldwide → **CloudFront**. Dynamic content needed with low latency in a few Regions → **S3 Cross-Region Replication**.

## AWS Global Accelerator vs CloudFront
- They both use the AWS global network and its edge locations around the world.
- Both services integrate with AWS Shield for DDoS protection.

| CloudFront (Content Delivery Network) | Global Accelerator |
|---|---|
| Improves performance for your cacheable content (such as images and videos) | No caching; it proxies packets at the edge to applications running in one or more AWS Regions. |
| Content is served at the edge | Improves performance for a wide range of applications over TCP or UDP |
| | Good for HTTP use cases that require static IP addresses |
| | Good for HTTP use cases that require deterministic, fast regional failover |

> Exam tip: TCP or UDP traffic, static IP addresses, or fast Regional failover → **Global Accelerator**. Caching images and videos at the edge → **CloudFront**.

Next Page: [Other Global Applications](Other-Global-Applications.md)
