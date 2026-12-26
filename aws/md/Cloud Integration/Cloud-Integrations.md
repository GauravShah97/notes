# Cloud Integrations
In decoupled architectures, applications need to communicate with one another.

There are two patterns of application communication:
1. Synchronous communications (application to application).
2. Asynchronous / Event based (application to queue to application).

Synchronous communication between applications can be problematic if there are sudden spikes of traffic.

# Simple Queue Service: Amazon SQS
- SQS is a fully managed service (~serverless), used to decouple applications.
- Consumers share the work to read messages and scale horizontally.

## Features
- Scales from 1 message per second to 10,000s per second.
- **Default retention of messages**: 4 days, maximum of 14 days.
- No limit to how many messages can be in the queue.
- Messages are deleted after they're read by consumers.
- Low latency (<10 ms on publish and receive).

## Types
- **Amazon SQS**: Standard Queue
- **Amazon SQS**: FIFO Queue

> Exam tip: Messages must be processed **in order**, exactly once → **SQS FIFO queue**.

# Amazon Kinesis Data Streams
- Kinesis Data Streams is a managed service to collect, process, and analyze real-time streaming data at any scale.

# Amazon Data Firehose
- Amazon Data Firehose loads Kinesis Data Streams into Amazon S3, Redshift, OpenSearch, etc.

> Exam tip: Real-time streaming data like clickstreams or IoT → **Kinesis Data Streams**. Load streaming data into S3, Redshift or OpenSearch → **Data Firehose**.

# Simple Notification Service: Amazon SNS
- SNS works on a pub/sub model. It is used to send 1 message to multiple receivers.
- The "event publishers" only send messages to one SNS topic.
- Any number of "event subscribers" can listen to the SNS topic notifications.
- Each subscriber to the topic will get all the messages.
- Up to 12,500,000 subscriptions per topic, with a limit of 100,000 topics.

> Exam tip: Decouple apps with a queue that consumers pull from → **SQS**. Push one message to many subscribers → **SNS** (pub/sub).

# Amazon MQ
- SQS and SNS are "cloud-native" services: proprietary protocols from AWS.
- Amazon MQ is a managed message broker service for RabbitMQ and ActiveMQ.
- Amazon MQ has both queue features (~SQS) and topic features (~SNS) but doesn't "scale" as much as SQS / SNS.
- Amazon MQ runs on servers and can run in Multi-AZ with failover.

> Exam tip: Moving an on-premises app that uses RabbitMQ or ActiveMQ to the cloud → **Amazon MQ**, not SQS or SNS.

# AWS Step Functions
- Build serverless visual workflows to orchestrate your Lambda functions.
- **Features**: sequence, parallel, conditions, timeouts, error handling, ...
- Can integrate with EC2, ECS, on-premises servers, API Gateway, SQS queues, etc.
- Possibility of implementing a human approval feature.
- **Use cases**: order fulfillment, data processing, web applications, any workflow.

> Exam tip: Orchestrate Lambda functions in a visual workflow, including human approval steps → **Step Functions**.

Next Page: [Cloud Monitoring](../Cloud%20Monitoring/Cloud-Monitoring.md)
