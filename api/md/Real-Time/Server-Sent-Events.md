# Server-Sent Events
Server-Sent Events (SSE) is one long lived HTTP (Hypertext Transfer Protocol) response through which the server keeps pushing text events to the client.

![A server pushing several events over one response](../../diagrams/server-sent-events.svg)

# Why it exists
- Many features only need updates from the server to the client, so a two way protocol is more than required.

# How it works
- The client makes a normal GET request, using `EventSource` in a browser.
- The server replies with `Content-Type: text/event-stream` and keeps the response open.
- Each event is a few lines of text ending with a blank line.
- After a drop, the browser reconnects and sends `Last-Event-ID`, so the server can resume.

```
id: 7
event: order-status
data: {"orderId": 901, "status": "shipped"}

```

```
const events = new EventSource("/orders/901/events");
events.addEventListener("order-status", (e) => console.log(JSON.parse(e.data)));
```

# Advantages
- **Simple**: plain HTTP, with no upgrade.
- **Automatic reconnection**: built into the browser.
- **Resume support**: through event IDs.

# Disadvantages
- **One way**: the client sends data with separate requests.
- **Text only**: binary data must be encoded.
- **Connection limit**: browsers allow about six connections per domain on HTTP/1.1. HTTP/2 removes this problem in practice.
- **Custom headers**: `EventSource` cannot set them.
- **Buffering**: some proxies hold back the data until it is turned off.

# Practical applications
- Notifications and activity feeds.
- Progress bars for long tasks.
- Live scores and prices.
- Streaming replies from AI (Artificial Intelligence) models.

> Careful, SSE vs WebSockets: SSE is server to client only. WebSockets work both ways.

# Pub/Sub vs SSE
Both push messages, but they solve different problems. Pub/sub (publish and subscribe) is asynchronous and can still deliver within milliseconds, so the real difference is who talks to whom.

| Point | Pub/sub | SSE |
|---|---|---|
| Between | Usually backend services. | A server and a client, such as a browser. |
| Middleman | A broker, which receives and routes messages. | None, it is a direct HTTP connection. |
| Sender knows receivers | No, it publishes to a topic. | Yes, it writes to each open connection. |
| Receiver offline | A durable subscription holds the message. Some systems just drop it. | It misses the event, unless the server stored it and replays it. |
| Lifetime | Subscriptions last until removed. | The connection can stay open indefinitely. |

- **Broker vs orchestrator**: a broker only routes messages. An orchestrator directs the steps of a workflow.
- **Closing SSE**: `EventSource` reconnects automatically. To stop it, the client calls `close()`, or the server answers the reconnect with 204.

They are often used together. [Pub/sub](../Asynchronous/Message-Queues.md) moves the event between services, and SSE covers the last hop to the user.

```
Order service -> broker (pub/sub) -> Notification service -> SSE -> Browser
```
