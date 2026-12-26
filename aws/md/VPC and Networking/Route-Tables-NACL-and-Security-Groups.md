# Route Tables
- Route tables are used to define access to the internet and between subnets. They are a set of rules that tell network traffic leaving a subnet where to go next. Think of it as a signpost: it never blocks traffic, it only chooses the direction.
- Each rule (a "route") has two parts, a destination and a target (the next hop):

| Destination | Target | Meaning |
|---|---|---|
| 10.0.0.0/16 | local | Traffic for an address inside the VPC stays inside the VPC. |
| 0.0.0.0/0 | igw-… | Everything else (the whole internet) goes to the Internet Gateway. |

- 0.0.0.0/0 means "any address not matched by a more specific rule". It is the default route.

## Route Table detailed working
- **Where traffic can go**: a route table decides where traffic leaving a subnet goes next, and the destination can be:
  - Other subnets in the VPC, through the local route.
  - The internet, through an Internet Gateway or NAT Gateway.
  - Your office or data center, through a VPN or Direct Connect.
  - Another VPC, through peering or Transit Gateway.
  - So internet-bound traffic does use the route table. The route just points at a gateway.
- **Incoming traffic**: a route table only applies to traffic leaving a subnet. It does not decide what is let in. Security Groups and NACLs do that.
  - Incoming traffic from the internet arrives at the Internet Gateway, which hands it to the instance (the instance needs a public IP).
  - The instance's reply leaves the subnet, so it follows the route table, and it needs the 0.0.0.0/0 → Internet Gateway route to get back out.
  - That is why a subnet without the Internet Gateway route can't be used from the internet in practice. Remember it as: the route table doesn't let traffic in, but it provides the way back out.
- **Outgoing traffic**: a subnet never sends traffic straight out of the VPC. It always sends it to a target, and the target does the rest:
  - **Public subnet**: 0.0.0.0/0 → Internet Gateway.
  - **Private subnet**: 0.0.0.0/0 → NAT Gateway, which then uses the Internet Gateway from its public subnet.

# NACL (Network ACL)
- A firewall which controls traffic from and to a subnet.
- Can have ALLOW and DENY rules.
- Are attached at the subnet level.
- Rules only include IP addresses.

# Security Groups
- The full notes on Security Groups are on the [EC2 Security](../Elastic%20Compute%20Cloud/EC2-Security.md) page.

![A Network ACL sits at the edge of the subnet and covers every instance in it. A Security Group sits around each instance.](../../diagrams/nacl-sg-placement.svg)

## Difference Between NACL and SG
| Security Group | Network ACL |
|---|---|
| Operates at the instance level | Operates at the subnet level |
| Supports allow rules only | Supports allow rules and deny rules |
| **Is stateful**: Return traffic is automatically allowed, regardless of any rules | **Is stateless**: Return traffic must be explicitly allowed by rules |

![With a Security Group the reply is allowed automatically. With a Network ACL an outbound rule must also allow the reply.](../../diagrams/nacl-sg-stateful-stateless.svg)

> Exam tip: Block one specific IP address → **NACL**, because Security Groups only have allow rules. Return traffic allowed automatically → **Security Group** (stateful). A NACL is stateless.

Next Page: [VPC Services](VPC-Services.md)
