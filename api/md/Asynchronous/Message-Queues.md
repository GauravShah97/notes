# Message Queues and Streams
A producer sends a message to a broker, and a consumer processes it later. The two never call each other directly.

![A producer and consumers connected by a broker](../../diagrams/message-queues.svg)

# Why it exists
- The sender should not fail or stall when the receiver is slow or down.
- A sudden spike of work can wait in line instead of overwhelming a service.

# Three models
| Model | How it delivers | Examples |
|---|---|---|
| Queue | Each message is handled by one consumer, then removed. | Amazon SQS (Simple Queue Service), RabbitMQ |
| Publish and subscribe | Each subscriber gets its own copy. | Amazon SNS (Simple Notification Service), Google Pub/Sub |
| Stream (log) | Messages are kept for a set period and can be read again. | Apache Kafka, Amazon Kinesis |

# Delivery guarantees
- **At most once**: a message may be lost, but is never repeated.
- **At least once**: a message is never lost, but may be repeated. This is the common choice.
- **Exactly once**: available only within limits, so consumers should still be idempotent.

# Ideas you must know
- **Acknowledgement**: the consumer confirms success, otherwise the message is delivered again.
- **Dead letter queue**: holds messages that keep failing, so they can be inspected.
- **Ordering**: usually guaranteed only within a partition or message group.
- **Consumer group**: consumers that share the work of one stream.
- **Outbox pattern**: save the business data and the event in one database transaction, then publish the event from the saved record.

```
{
  "messageId": "a1f9",
  "type": "OrderPlaced",
  "orderId": 901,
  "total": 450
}
```

# Advantages
- **Decoupling**: producers and consumers change and scale independently.
- **Resilience**: messages wait while a consumer is down.
- **Load levelling**: spikes are absorbed by the queue.
- **Fan out**: new consumers can be added without touching the producer.

# Disadvantages
- **More infrastructure**: the broker must be run and monitored.
- **Eventual consistency**: results are not immediate.
- **Duplicates and ordering**: your code has to handle them.
- **Harder debugging**: one action is spread across several services.

# Practical applications
- Order processing and payments.
- Sending emails and notifications.
- Image and video processing.
- Log, analytics and event pipelines.

# Related
- HLD: [Message Queues](../../../hld/html/reliability/Message-Queues.md)

> Careful, queue vs stream: A queue removes a message once it is processed. A stream keeps it, so it can be replayed.
