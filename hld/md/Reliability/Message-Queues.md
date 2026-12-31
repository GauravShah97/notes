# Message Queues
A message queue lets parts of a system communicate asynchronously: messages are sent, stored and processed later, so the parts do not depend on each other being available.

![Producers sending to a broker that feeds consumers](../../diagrams/queue.svg)

# Why it exists
- **Decoupling**: producers and consumers work independently.
- **Scaling**: add consumers to process more.
- **Reliability**: failed messages are retried, so data is not lost when a consumer crashes.

# Models
| Model | Delivery |
|---|---|
| **Point to point** | Each message is processed by one consumer, then removed. |
| **Publish and subscribe** | A message on a topic reaches every subscriber. |
| **Priority queue** | Higher priority messages are consumed first. |

# How a message flows
1. A **producer** creates a message: data, a task, an event or a command.
2. The **broker** stores it, in memory or on disk.
3. A **consumer** receives it, by polling or by being pushed to.
4. The consumer sends an **acknowledgment**.
5. On failure the message is retried, or moved to a **dead-letter queue**.

# Delivery guarantees
- **At most once**: may be lost, never repeated.
- **At least once**: never lost, may be repeated.
- **Exactly once**: only within limits, so consumers should be idempotent.

# Push and pull
| | RabbitMQ (mainly push) | Kafka (pull) |
|---|---|---|
| **Who sets the pace** | The broker, limited by the prefetch setting | The consumer |
| **Good for** | Flexible routing and task queues | High volume, batches and replay |

![RabbitMQ exchange routing to queues and Kafka partitions read by a consumer group](../../diagrams/rabbit-kafka.svg)

# RabbitMQ parts
- **Producer**: sends to an exchange.
- **Exchange**: routes messages to queues using **bindings**.
  - **Direct**: the routing key must equal the binding key.
  - **Topic**: the routing key is matched against a pattern with wildcards.
  - **Fanout**: every bound queue gets the message.
- **Queue**: stores messages until a consumer acknowledges them.
- **Requeue**: a failed message can be put back, or sent to a dead-letter exchange.

# Kafka parts
- **Cluster**: several brokers holding topics split into **partitions**.
- **Partition**: an ordered log. Within one consumer group, only one consumer reads a partition; other groups read it independently.
- **Offset**: the position a group has reached, stored in Kafka itself.
- **KRaft**: manages cluster metadata. Older versions used ZooKeeper, removed in Kafka 4.0.
- **Dead-letter topic**: with ordinary consumer groups, the application or a framework builds it.

# Example: order processing
1. The shop publishes an order message.
2. The queue holds it until a worker is free.
3. The worker charges the customer, updates inventory and informs shipping.
4. The worker acknowledges, and the message is done.
5. In a rush, add more workers.

# In AWS
- **SQS**: queue (point to point), with dead-letter queues.
- **SNS**: publish and subscribe.
- **EventBridge**: routes events to the targets that want them, for example with rules.
- **Kinesis Data Streams** or **MSK** (managed Kafka): streams that can be replayed.
- **Amazon MQ**: managed RabbitMQ or ActiveMQ.
- **In AWS notes**: [Cloud Integrations](../../../aws/html/cloud-integration/Cloud-Integrations.md).

# Related
- API: [Message Queues and Streams](../../../api/html/asynchronous/Message-Queues.md)
- API: [Webhooks](../../../api/html/asynchronous/Webhooks.md)
- LLD: [Observer Pattern](../../../lld/html/behavioral/Observer-Pattern.md)

