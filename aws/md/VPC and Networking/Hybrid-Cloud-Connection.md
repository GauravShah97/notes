# Hybrid Cloud
If your data center is on-premises and you wish to connect to an Amazon VPC, we can use 2 options:
1. [Site-to-Site VPN](#site-to-site-vpn)
2. [Direct Connect](#direct-connect-dx)

# Site-to-Site VPN
- Connect an on-premises VPN to AWS.
- The connection is automatically encrypted.
- Goes over the public internet.
- It only takes a few minutes to set up.

## Components of a Site-to-Site VPN
- **Customer Gateway (CGW)**: sits at the customer's end, i.e. in their on-premises data center.
- **Virtual Private Gateway (VGW)**: sits at the AWS end (attached to the VPC).

![The Customer Gateway in the corporate data center and the Virtual Private Gateway on the VPC are the two ends of the encrypted tunnel, which runs over the public internet.](../../diagrams/site-to-site-vpn.svg)

# Direct Connect (DX)
- Establish a physical connection between on-premises and AWS.
- The connection is private, secure and fast.
- Goes over a private network.
- Takes at least a month to establish and is a lot more expensive than Site-to-Site VPN.

![Site-to-Site VPN reaches the VPC over the public internet, while Direct Connect uses a dedicated private connection.](../../diagrams/vpn-vs-direct-connect.svg)

> Exam tip: Encrypted, over the public internet, set up in minutes → **Site-to-Site VPN**. Private, dedicated physical line, takes a month or more → **Direct Connect**.

# AWS Client VPN
- AWS Client VPN allows us to connect our computer privately with the AWS VPC.
- Connect from your computer using OpenVPN to your private network in AWS and on-premises.
- Allows you to connect to your EC2 instances over a private IP (just as if you were in the private VPC network).
- Goes over the public internet.

![A computer running an OpenVPN client reaches the VPC over the internet, and the VPC reaches the on-premises data center over a Site-to-Site VPN.](../../diagrams/client-vpn.svg)

> Exam tip: One person's laptop connecting privately into a VPC → **Client VPN**.

# Transit Gateway
- AWS Transit Gateway allows us to have transitive peering between thousands of VPCs and on-premises, in a hub-and-spoke (star) connection.
- Works with Direct Connect Gateway and VPN connections.

![A Transit Gateway in the middle connects three VPCs, a Direct Connect Gateway and a VPN connection, so each network connects once and reaches all the others through the hub.](../../diagrams/transit-gateway.svg)

> Exam tip: One hub connecting thousands of VPCs and on-premises networks → **Transit Gateway**.

Next Page: [AWS Global Infrastructure](../Global%20Infrastructure/AWS-Global-Infrastructure.md)
