# Monolith and Microservices
A **monolith** is built and run as one unit. **Microservices** are several independent services, each responsible for one business function, that communicate through APIs.

![One large application next to several small services with their own databases](../../diagrams/monolith.svg)

# Why microservices exist
- A large codebase becomes hard to change, and every small update redeploys everything.
- Teams want to build, release and scale their parts independently.

# Comparison
| Aspect | Monolith | Microservices |
|---|---|---|
| **Development and deployment** | Simple: everything is in one place | Many pieces to design, deploy and run |
| **Performance** | No network calls between parts | Network calls add latency and can fail |
| **Debugging** | Straightforward | Needs central logging, tracing and monitoring |
| **Scaling** | The whole application | Each service on its own |
| **Faults** | One failure can stop everything | Failures can be isolated |
| **Technology** | One stack | Each service can choose |
| **Cost** | Less infrastructure | Containers, orchestration (such as Kubernetes) and DevOps effort |

# When to use a monolith
- The team or product is small.
- The domain is not yet well understood.

# When to use microservices
- Parts of the system need very different scaling.
- Several teams must release without waiting for each other.

# In AWS
- **Monolith**: EC2 or Elastic Beanstalk.
- **Microservices in containers**: ECS or EKS, with Fargate if you do not want to manage servers.
- **Microservices as functions**: Lambda, for short, event-driven work.
- **In AWS notes**: [Serverless Offerings](../../../aws/html/other-compute-options/Serverless-Offerings.md).

> Remember: Start with a well-organized monolith. Split it when a real problem needs it. See [Migrating to Microservices](../Microservices/Migrating-to-Microservices.md).
