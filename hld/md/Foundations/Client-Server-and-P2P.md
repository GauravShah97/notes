# Client-Server and Peer to Peer
In the **client-server** model, clients ask and a central server answers. In **peer to peer** (P2P), every node is both a client and a server.

![Clients around a server, next to peers connected to each other](../../diagrams/client-server.svg)

# Comparison
| Aspect | Client-server | Peer to peer |
|---|---|---|
| **Control** | Central | Spread across the peers |
| **Scaling** | Add servers | Capacity grows as peers join |
| **Failure** | The server must be made redundant | Losing one peer matters little |
| **Security and consistency** | Easier to enforce | Harder |

# Practical applications
- **Client-server**: websites, email, banking.
- **Peer to peer**: BitTorrent, blockchains. Video calls often connect peers directly, with servers to help set up the call.

> Remember: Most business systems are client-server.
