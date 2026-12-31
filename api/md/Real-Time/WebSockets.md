# WebSockets
WebSocket is a protocol that keeps one connection open, so the client and the server can both send messages at any time (full duplex).

![A WebSocket handshake followed by messages in both directions](../../diagrams/websockets.svg)

# Why it exists
- In plain request and response, the client has to speak first every time.
- Live features need the server to push data with very little delay.

# How it works
- The client sends an HTTP (Hypertext Transfer Protocol) request asking to upgrade.
- The server replies `101 Switching Protocols`.
- The same connection then carries small messages both ways until either side closes it.
- Use `wss://` (encrypted), not `ws://`.

```
const socket = new WebSocket("wss://example.com/chat");

socket.onopen    = () => socket.send(JSON.stringify({ text: "Hello" }));
socket.onmessage = (e) => console.log(JSON.parse(e.data));
socket.onclose   = () => console.log("Closed, reconnect with backoff");
```

# Advantages
- **Low latency**: no new connection for each message.
- **Two way**: either side can send at any time.
- **Small overhead**: no HTTP headers on every message.
- **Binary and text**: both are supported.

# Disadvantages
- **Stateful**: each client stays attached to one server, which makes scaling harder.
- **Reconnection**: your code must detect drops, reconnect and recover missed messages.
- **Infrastructure**: proxies and load balancers need the right settings and timeouts.
- **No built in structure**: you design your own message types.

# Scaling and safety
- **Backplane**: servers share messages through something like Redis publish and subscribe.
- **Heartbeat**: ping and pong messages find dead connections.
- **Authentication**: check it during the handshake, and check the Origin header for browser clients.

# Practical applications
- Chat applications.
- Multiplayer games.
- Collaborative editors and whiteboards.
- Trading screens.

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)

> Remember: If only the server needs to push, [Server-Sent Events](Server-Sent-Events.md) is usually simpler.
