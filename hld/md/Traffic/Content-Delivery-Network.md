# Content Delivery Network
A CDN is a network of servers in many places that keeps copies of content, such as images, videos, scripts and stylesheets, close to users.

![A user served by a nearby edge server which fetches from the origin only on a miss](../../diagrams/cdn.svg)

# How it works
1. The user's request goes to the nearest **edge server**.
2. If the content is cached there, it is returned at once.
3. If not, the edge fetches it from the **origin** server, returns it and keeps a copy.

# Why it exists
- **Faster loading**: content travels a shorter distance.
- **Lower cost**: less bandwidth from the origin.
- **Reliability**: copies absorb traffic surges.
- **Security**: protection against DDoS and bots.
- **Search ranking**: faster sites tend to rank better.

# Design points to know
- **TTL**: how long an edge keeps a copy.
- **Invalidation**: purge a file, or change its name (for example a version in the name).
- **Dynamic content**: personal or fast-changing responses usually go to the origin.

# In AWS
- **CloudFront**: caches at edge locations, in front of S3, a load balancer or any HTTP server.
- **Global Accelerator**: not a cache; it carries traffic over the AWS network to a healthy endpoint, usually in the Region nearest the user.
- **In AWS notes**: [Global Applications](../../../aws/html/global-infrastructure/Global-Applications.md).

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)

> Examples are Cloudflare, Akamai and Amazon CloudFront.
