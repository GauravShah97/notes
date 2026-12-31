# Load Balancer
A load balancer is a device or software that spreads incoming traffic across several servers, so that no single server is overwhelmed.

![A load balancer sending requests to three servers](../../diagrams/load-balancer.svg)

# Why it exists
- **High availability**: traffic goes only to healthy servers.
- **Scalability**: add servers to handle more traffic.
- **Performance**: no single server is overloaded.

# How it works
1. The client sends a request, which reaches the load balancer first.
2. The load balancer checks which backend servers are healthy.
3. It picks one with an algorithm and forwards the request.
4. It returns the response. The client does not know which server answered.

# Layer 4 and Layer 7
| Type | Works at | Routes by |
|---|---|---|
| **Layer 4** (transport) | TCP or UDP | IP addresses and ports |
| **Layer 7** (application) | HTTP or HTTPS | URL, headers, cookies |

# Algorithms
| Algorithm | Kind | Good | Weak |
|---|---|---|---|
| **Round robin** | Static | Very simple, equal number of requests each | Treats a small server like a big one |
| **Weighted round robin** | Static | Bigger servers get more | Ignores that some requests are far heavier |
| **IP hash** | Static | Same client reaches the same server | Clients behind one proxy share an IP and can overload a server |
| **Least connections** | Dynamic | Follows current load | An open connection may be idle, and capacity is ignored |
| **Weighted least connections** | Dynamic | Also considers capacity | Weights must be maintained |
| **Least response time** | Dynamic | Favors the fastest server | Needs constant measurement |

# Design points to know
- **Health checks**: remove failing servers automatically.
- **Sticky sessions**: convenient, but uneven. Prefer stateless servers.
- **Redundancy**: run more than one load balancer, so it is not a single point of failure.

# In AWS
- **Application Load Balancer** (layer 7): HTTP and HTTPS, routing by path or host.
- **Network Load Balancer** (layer 4): TCP and UDP, very high throughput, static IP addresses.
- **Gateway Load Balancer** (layer 3 gateway): sends traffic through firewalls and other appliances.
- **In AWS notes**: [ELB and ASG](../../../aws/html/elb-and-asg/ELB-and-ASG.md).

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)

> Examples are NGINX, HAProxy and AWS Elastic Load Balancing.
