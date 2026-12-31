# Idempotent APIs
An API is idempotent when sending the same request many times has the same effect as sending it once. This matters because requests are retried after network failures.

![A retried request with the same key returning the stored response](../../diagrams/idempotency.svg)

# HTTP methods
| Method | Idempotent |
|---|---|
| GET, PUT, DELETE | Yes, by definition |
| PATCH | No, though a request can be designed to be |
| POST | No, unless you add an idempotency key |

# Idempotency key
1. The client creates a unique key per operation, such as a UUID, and sends it with the request. A retry sends the **same** key.
2. The server saves the key with the status **Created**.
3. When the work is done, it saves the response and marks the key **Consumed**.

```
POST /payments
Idempotency-Key: 7f9c2e1a-4b6d-4a0e-9c31-2f8a5d6b1e44
```

# Handling a request
| Key state | Response |
|---|---|
| Not seen | Process it, then return 201 Created |
| Created (still running) | Return 409 Conflict |
| Consumed | Return the stored response, without doing the work again |

# Parallel requests
- Two copies can arrive at once, so the check and the insert must be one **atomic** step.
- A **unique constraint** on the key, or Redis **SET** with the NX option, does this.
- A lock inside one application server is not enough when there are several servers.

# Design points to know
- **Several regions**: replication between regions is delayed, including in Redis. Send a given key to one region, or use a store with strong consistency across regions.
- **Expiry**: keep keys long enough to cover retries.
- **Transactions**: save the business change and the key state together.

# In AWS
- **DynamoDB**: save the key with a conditional write, so only one request wins. TTL removes old keys, but it can take a few days, so check the expiry time yourself.
- **SQS FIFO**: drops messages with the same deduplication ID within 5 minutes.
- **Lambda**: Powertools for AWS Lambda has a ready-made idempotency utility.

# Related
- API: [HTTP Status Codes](../../../api/html/request-and-response/HTTP-Status-Codes.md)
- API: [REST](../../../api/html/request-and-response/REST.md)

> Remember: Same key, same result, done once.
