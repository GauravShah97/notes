# Serverless
- Serverless is a new paradigm in which the developers don't have to manage servers.
- They just deploy code or functions.

Serverless does not mean there are no servers. It means you just don't manage / provision / see them.

- **A few examples**: Amazon S3, DynamoDB, Fargate, Lambda.

# AWS Lambda (Function as a Service)
- Lambda provides virtual functions in the cloud. Users do not need to manage any servers, hence serverless.
- Lambda is mainly used for short executions (limited by time).
- Lambda runs on demand and scaling is automated.
- Lambda has an invocation time limit of up to 15 minutes.
- **Use cases of Lambda**: Serverless thumbnail creation, serverless cron job.

## AWS Lambda Pricing
- Billed by the number of invocations (requests) and by the duration, which depends on the time run and the RAM provisioned.

## Lambda Container Image
- The container image of Lambda must implement the Lambda Runtime API.
- But generally, ECS / Fargate is preferred for running arbitrary Docker images.

# Amazon API Gateway
- Amazon API Gateway is a fully managed service for developers to easily create, publish, maintain, monitor, and secure APIs.
- Amazon API Gateway is serverless and scalable. It supports RESTful APIs and WebSocket APIs.
- It has support for security, user authentication, API throttling, API keys, monitoring.

> Exam tip: A serverless REST API in front of Lambda functions → **API Gateway**.

# Batch vs Lambda
| Lambda | Batch |
|---|---|
| **Time limit**: 15 minutes | No time limit |
| Limited runtimes | Any runtime as long as it's packaged as a Docker image |
| Limited temporary disk space | Rely on EBS / instance store for disk space |
| Serverless | Relies on EC2 (can be managed by AWS) |

> Exam tip: Short, event-driven code (up to 15 minutes) with no servers → **Lambda**. Long-running batch jobs in Docker images → **AWS Batch**.

Next Page: [Amazon S3](../S3/Amazon-S3.md)
