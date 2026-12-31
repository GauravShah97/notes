# REST
REST (Representational State Transfer) is an architectural style in which data is modelled as resources with URLs (Uniform Resource Locators), acted on with standard HTTP (Hypertext Transfer Protocol) methods. Roy Fielding described it in 2000.

![A REST client working with a resource](../../diagrams/rest.svg)

# Why it exists
- It reuses how the web already works (URLs, methods, status codes, caching).
- It is a much simpler alternative to heavy protocols such as SOAP (Simple Object Access Protocol).

# Principles
- **Client and server**: each can change independently.
- **Stateless**: every request carries everything needed to handle it.
- **Cacheable**: responses say whether they may be reused.
- **Uniform interface**: resources have URLs and are handled in the same way.
- **Layered**: proxies, gateways and load balancers can sit in between.

# Methods
| Method | Meaning | Idempotent |
|---|---|---|
| GET | Read a resource | Yes |
| POST | Create a resource or start an action | No |
| PUT | Replace a resource | Yes |
| PATCH | Change part of a resource | Not necessarily |
| DELETE | Remove a resource | Yes |

# Status codes
- **2xx success**: 200 OK, 201 Created, 204 No Content.
- **4xx client error**: 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 429 Too Many Requests.
- **5xx server error**: 500 Internal Server Error, 503 Service Unavailable.
- **Full list**: see [HTTP Status Codes](HTTP-Status-Codes.md).

```
GET /users/42/orders?limit=2

200 OK
Content-Type: application/json

{
  "items": [ { "id": 901, "total": 450 }, { "id": 877, "total": 120 } ],
  "next": "/users/42/orders?limit=2&cursor=877"
}
```

# Advantages
- **Simple**: easy to learn, and testable with a browser or curl.
- **Scales well**: stateless servers can be added behind a load balancer.
- **Cacheable**: GET responses can be cached by browsers and CDNs (Content Delivery Networks).
- **Universal**: every language and platform supports it.

# Disadvantages
- **Over-fetching**: you receive fields you do not need.
- **Under-fetching**: one screen may need several calls.
- **No enforced contract**: use OpenAPI to describe the API (Application Programming Interface).
- **Request only**: the server cannot start a conversation.

# Practical applications
- Public APIs, such as those of GitHub and Stripe.
- Backends for web and mobile apps.
- CRUD (Create, Read, Update, Delete) services.

# Design points to know
- **Nouns in URLs**: `/orders/901`, not `/getOrder`.
- **Pagination**: cursor based paging stays fast and stable on large, changing data.
- **Versioning**: for example `/v1/users`.
- **Idempotency key**: the client sends a unique key with a POST, so a retry does not create a second payment.

# Related
- LLD: [Low-Level Design](../../../lld/html/foundations/Low-Level-Design.md)
- HLD: [Rate Limiters](../../../hld/html/reliability/Rate-Limiters.md)
- HLD: [Idempotent APIs](../../../hld/html/reliability/Idempotent-APIs.md)

> Remember: JSON (JavaScript Object Notation) is the usual format, but REST does not require it.
