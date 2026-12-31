# Distributed Transactions
A transaction that spans several services or databases. The common answers are two-phase commit, three-phase commit and the saga pattern.

![A coordinator asking participants to prepare and then commit](../../diagrams/two-phase-commit.svg)

# Two-phase commit (2PC)
1. **Prepare** (voting): the coordinator asks every participant if it can commit. Each votes yes or no.
2. **Commit** (decision): if all vote yes, the coordinator says commit; otherwise abort. Participants acknowledge.

- **Good**: atomic, with no partial commits.
- **Weak**: slow, and **blocking**. If the coordinator fails after prepare, participants must hold their locks and wait.

# Three-phase commit (3PC)
1. **Can commit**: participants say whether they can.
2. **Pre-commit**: they get ready to commit and acknowledge.
3. **Commit**: they commit.

- **Good**: timeouts reduce blocking.
- **Weak**: more complex, and still unsafe under network partitions. Rarely used in practice.

# Saga
A series of **local transactions**, each committed on its own. If a step fails, **compensating transactions** undo the earlier ones.

| Style | How it works | Suits | Challenge |
|---|---|---|---|
| **Choreography** | Services react to each other's events | Few services, simple flows | Hard to follow as it grows |
| **Orchestration** | A central orchestrator sends commands | Complex flows | Depends on the orchestrator |

![An order saga that refunds the payment when stock is unavailable](../../diagrams/saga.svg)

# Compensation
- If payment fails, cancel the order.
- If stock cannot be reserved, refund the payment and cancel the order.

# Design points to know
- **No isolation**: other requests can see a saga's half-finished state.
- **Idempotent steps**: messages may be delivered twice.
- **Outbox**: save the change and the event together.

# In AWS
- **Orchestrated saga**: Step Functions calls each step and runs compensations on failure.
- **Choreographed saga**: services react to events through EventBridge, SNS or SQS.
- **In AWS notes**: [Cloud Integrations](../../../aws/html/cloud-integration/Cloud-Integrations.md).

# Related
- SQL: [Isolation Levels](../../../sql/html/fundamentals/Isolation-Levels.md)
- Database: [ACID, BASE and CAP](../../../db/html/overview/ACID-BASE-and-CAP.md)

> Remember: In microservices, a saga is usually preferred to 2PC.
