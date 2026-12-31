# Webhooks
A webhook is an HTTP (Hypertext Transfer Protocol) POST that another system sends to your URL (Uniform Resource Locator) when something happens. It is sometimes called a reverse API (Application Programming Interface).

![A payment provider calling your webhook endpoint](../../diagrams/webhooks.svg)

# Why it exists
- Without it you would have to ask again and again whether something has happened (polling).

# How it works
- You register a public HTTPS (Hypertext Transfer Protocol Secure) URL with the provider, and choose the events.
- When an event happens, the provider sends a POST with the details.
- You reply with a 2xx status quickly. Otherwise the provider usually retries.

```
POST /webhooks/payments
X-Signature: sha256=5d41...

{
  "id": "evt_123",
  "type": "payment.succeeded",
  "data": { "orderId": 901, "amount": 450 }
}
```

# Advantages
- **Near real time**: you hear about an event soon after it happens.
- **Efficient**: no wasted polling requests.
- **Simple**: it is just an HTTP endpoint.

# Disadvantages
- **Public endpoint**: anyone on the internet can try to call it.
- **Missed deliveries**: your system may be down when the call arrives.
- **Duplicates and order**: events can repeat or arrive out of order.
- **Harder local testing**: you need a tunnel or a replay tool.

# Handling them safely
- **Verify the signature**: usually an HMAC (Hash-based Message Authentication Code) of the raw body with a shared secret.
- **Check the timestamp**: reject old requests to stop replays.
- **Respond first, work later**: store the event or put it on a [queue](Message-Queues.md), then return 2xx.
- **Be idempotent**: record the event ID and ignore repeats.
- **Reconcile**: periodically ask the provider's API for anything you missed.

# Practical applications
- Payment results from Stripe or PayPal.
- Code push events from GitHub that start a build.
- Delivery status of messages and emails.

# Related
- HLD: [Message Queues](../../../hld/html/reliability/Message-Queues.md)

> Remember: If you let your users register webhook URLs, block internal addresses, or your server can be tricked into calling them (SSRF, Server-Side Request Forgery).
