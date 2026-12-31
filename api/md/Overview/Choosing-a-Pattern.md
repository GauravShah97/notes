# Choosing a Pattern
There are eight common ways for applications to communicate. They fall into three families.

| Family | Patterns | The caller |
|---|---|---|
| Request and response | [SOAP](../Request-and-Response/SOAP.md) (Simple Object Access Protocol), [REST](../Request-and-Response/REST.md) (Representational State Transfer), [GraphQL](../Request-and-Response/GraphQL.md), [gRPC](../Request-and-Response/gRPC.md) (gRPC Remote Procedure Calls) | Asks and usually waits for the answer. |
| Asynchronous | [Message Queues](../Asynchronous/Message-Queues.md), [Webhooks](../Asynchronous/Webhooks.md) | Hands something off and does not wait for the work to finish. |
| Real time | [WebSockets](../Real-Time/WebSockets.md), [Server-Sent Events](../Real-Time/Server-Sent-Events.md) | Keeps a connection open so data can be pushed. |

# How to choose
| Your need | Start with |
|---|---|
| Ordinary API (Application Programming Interface) | REST |
| Clients need varied, connected data | GraphQL |
| Fast internal service calls | gRPC |
| Work that can happen later | Queue or stream |
| Another company must notify you | Webhook |
| Two-way live interaction | WebSockets |
| Server-only live updates | SSE (Server-Sent Events) |
| The other system demands it | SOAP |

# Real systems mix them
An online shop might use:
- **REST**: the web and mobile app call the backend.
- **gRPC**: backend services call each other.
- **Webhook**: the payment provider confirms a payment.
- **Queue**: the receipt email is sent later.
- **SSE**: the customer watches the order status change.

# Concerns common to all of them
- **Timeouts**: never wait forever for another system.
- **Retries with backoff**: wait longer after each failure, and add some randomness (jitter).
- **Idempotency**: doing the same operation twice has the same effect as doing it once.
- **Circuit breaker**: stop calling a failing system for a while, so it can recover.
- **Security**: encrypt with TLS (Transport Layer Security), authenticate the caller and check what the caller is allowed to do.
- **Observability**: pass a correlation ID through every call, so one request can be traced across services.

# Related
- LLD: [Low-Level Design](../../../lld/html/foundations/Low-Level-Design.md)
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)

> Remember: Any message or request can be lost, delayed or repeated. Design for all three.
