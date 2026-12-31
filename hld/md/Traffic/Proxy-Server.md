# Proxy Server
A proxy server is an intermediary between clients and servers. It forwards requests and responses, and can improve security, privacy and performance.

![A forward proxy in front of clients and a reverse proxy in front of servers](../../diagrams/proxy.svg)

# Forward proxy
Acts **for the client**.
- Hides the client's IP address from the server.
- Controls outbound traffic, for example blocking social sites on an office network.
- Caches pages, and can combine identical requests into one.
- Can reach content restricted by location.

# Reverse proxy
Acts **for the server**.
- Hides backend server details.
- Helps absorb attacks such as DDoS (Distributed Denial of Service).
- Caches responses, which reduces server load and latency.
- Can balance load. A CDN is a kind of reverse proxy.

# Proxy vs VPN
| Feature | Proxy | VPN (Virtual Private Network) |
|---|---|---|
| **Does** | Passes one application's traffic through a server | Sends all device traffic through an encrypted tunnel |
| **Encryption** | Usually none of its own | Strong |
| **Speed** | Often faster | Slightly slower |
| **Use** | Hide your IP or bypass a location block | Privacy and security for everything |

# Reverse proxy vs load balancer
- A reverse proxy is the general idea: it stands in front of servers and can cache, filter, encrypt and route.
- A load balancer spreads traffic across several servers. A Layer 7 load balancer is itself a reverse proxy.

# Proxy vs firewall
| Feature | Proxy | Firewall |
|---|---|---|
| **Works at** | Application level | Mainly packet and connection level |
| **Purpose** | Privacy, filtering, caching | Block unauthorized and malicious traffic |

# In AWS
- **Reverse proxy**: CloudFront, Application Load Balancer or API Gateway.
- **Forward proxy**: AWS Network Firewall has a proxy option in some Regions, or you run your own (such as Squid) on EC2.
- **Firewalls**: security groups, network ACLs, AWS WAF and Network Firewall.
- **VPN**: Client VPN and Site-to-Site VPN.
- **In AWS notes**: [DDoS Protection and Firewalls](../../../aws/html/security-and-compliance/DDoS-Protection-and-Firewalls.md).

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)

> Remember: Forward proxy hides the client. Reverse proxy hides the server.
