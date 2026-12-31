# Networking Basics
Networking is how two programs on different machines exchange data. It is described in **layers**, where each layer does one job and relies on the layer below it.

![A request wrapped in one header per layer: Ethernet, IP, TCP, TLS and the HTTP message](../../diagrams/encapsulation.svg)

# Why it matters
- Load balancers, proxies, firewalls and CDNs are described by the layer they work at.
- It helps you find where a problem is: the name, the connection, the encryption or the application.

# OSI and TCP/IP
**OSI** (Open Systems Interconnection) is a seven layer reference model used to describe networking. The internet runs on the simpler **TCP/IP** model.

| OSI layer | Job | Examples | TCP/IP layer |
|---|---|---|---|
| **7 Application** | What the program says | HTTP, DNS, SMTP | Application |
| **6 Presentation** | Data format, encryption, compression | JSON, TLS (often placed here) | Application |
| **5 Session** | Opening, keeping and closing a conversation | Session handling | Application |
| **4 Transport** | Delivery between programs, using ports | TCP, UDP | Transport |
| **3 Network** | Delivery between machines across networks | IP, routers | Internet |
| **2 Data Link** | Delivery on the local network | Ethernet, Wi-Fi, MAC addresses | Link |
| **1 Physical** | Signals | Cables, radio | Link |

# Encapsulation
The sender wraps the data in one header per layer, and the receiver removes them in reverse order.

| Header | Carries |
|---|---|
| **Ethernet or Wi-Fi** | MAC addresses for the next hop |
| **IP** | Source and destination IP addresses |
| **TCP or UDP** | Source and destination ports |
| **HTTP** | Method, path, headers and body |

The MAC addresses change at every hop. The IP addresses normally stay the same from end to end, unless NAT (Network Address Translation) or a proxy is in the way.

# TCP and UDP
| Feature | TCP | UDP |
|---|---|---|
| **Connection** | Set up before sending | None |
| **Delivery** | Resends lost data and keeps the order | No guarantee |
| **Speed** | More overhead | Less overhead |
| **Used by** | HTTP/1.1, HTTP/2, WebSockets, gRPC | DNS (mostly), video calls, games, QUIC (HTTP/3) |

# What happens when you type a URL
1. **DNS**: the browser turns the domain name into an IP address, from a cache or a DNS server.
2. **TCP**: it opens a connection with a three-way handshake (SYN, SYN-ACK, ACK).
3. **TLS**: for HTTPS, both sides check the certificate and agree on encryption keys.
4. **HTTP request**: the browser asks for the page, often reaching a CDN or load balancer first.
5. **Response**: the server sends back a status code, headers and the HTML.
6. **Rendering**: the browser draws the page and requests the CSS, scripts and images.

HTTP/3 replaces steps 2 and 3 with one QUIC handshake over UDP.

# Design points to know
- **Latency**: every handshake costs round trips, so reuse connections.
- **Layer 4 or layer 7**: layer 4 sees addresses and ports; layer 7 sees the request itself.
- **HTTPS at layer 7**: the device must decrypt the traffic to read the path or headers.

# Related
- HLD: [Load Balancer](../../../hld/html/traffic/Load-Balancer.md)
- HLD: [Proxy Server](../../../hld/html/traffic/Proxy-Server.md)
- HLD: [Content Delivery Network](../../../hld/html/traffic/Content-Delivery-Network.md)
- API: [Choosing a Pattern](../../../api/html/overview/Choosing-a-Pattern.md)
- API: [WebSockets](../../../api/html/real-time/WebSockets.md)
- API: [gRPC](../../../api/html/request-and-response/gRPC.md)
- AWS: [ELB and ASG](../../../aws/html/elb-and-asg/ELB-and-ASG.md)
- AWS: [Networking Basics](../../../aws/html/vpc-and-networking/Networking-Basics.md)

> Remember: TCP and UDP are layer 4, IP is layer 3, and HTTP is layer 7.
