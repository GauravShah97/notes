# AWS Cloud Best Practices

- **Scalability**: vertical and horizontal.
- **Disposable Resources**: servers should be disposable and easily configured.
- **Automation**: Serverless, Infrastructure as a Service, Auto Scaling, etc.
- **Loose Coupling**:
  - Monoliths are applications that do more and more over time and become bigger.
  - Break them down into smaller, loosely coupled components.
  - A change or a failure in one component should not cascade to other components.
- **Services, not Servers**:
  - Don't use just EC2.
  - Use managed services, databases, serverless, etc.

# Well-Architected Framework
- The AWS Well-Architected Framework has 6 pillars.

## 1. Operational Excellence
- This pillar is about **running workloads well and getting better over time**: automating changes, monitoring, responding to events, and learning from failures.
**Design principles**:

| Principle | Description |
|---|---|
| **Perform operations as code** | Infrastructure as Code. |
| **Make frequent, small, reversible changes** | In case of any failure, you can reverse the change. |
| **Refine operations procedures frequently** | Ensure that team members are familiar with them. |
| **Anticipate failure** |  |
| **Learn from all operational failures** |  |
| **Use managed services** | Reduces operational burden. |
| **Implement observability for actionable insights** | Performance, reliability, cost, etc. |

## 2. Security
- Protecting information and systems: managing **who can do what** (identity and access), protecting data **in transit and at rest** (encryption), detecting threats, and being able to respond to incidents.
**Design principles**:

| Principle | Description |
|---|---|
| **Implement a strong identity foundation** | Centralize privilege management and reduce (or even eliminate) reliance on long-term credentials. Principle of least privilege, IAM. |
| **Enable traceability** | Integrate logs and metrics with systems to automatically respond and take action. |
| **Apply security at all layers** | Like edge network, VPC, subnet, load balancer, every instance, operating system, and application. |
| **Automate security best practices** |  |
| **Protect data in transit and at rest** | Encryption, tokenization, and access control. |
| **Keep people away from data** | Reduce or eliminate the need for direct access or manual processing of data. |
| **Prepare for security events** | Run incident response simulations and use tools with automation to increase your speed for detection, investigation, and recovery. |

## 3. Reliability
- The ability of a system to **do its job correctly and consistently**, and to **recover** from failures automatically. This is where **multiple AZs**, backups, and auto scaling live.
**Design principles**:

| Principle | Description |
|---|---|
| **Test recovery procedures** | Use automation to simulate different failures or to recreate scenarios that led to failures before. |
| **Automatically recover from failure** | Anticipate and remediate failures before they occur. |
| **Scale horizontally to increase aggregate system availability** | Distribute requests across multiple, smaller resources to ensure that they don't share a common point of failure. |
| **Stop guessing capacity** | Maintain the optimal level to satisfy demand without over or under provisioning. Use Auto Scaling. |
| **Manage change in automation** | Use automation to make changes to infrastructure. |

> **Careful, Reliability vs. Performance Efficiency**: Reliability = *staying up / recovering*. Performance = *being fast / using the right resources*. The exam plays these against each other.

## 4. Performance Efficiency
- Using **the right resources, sized correctly**, and keeping that efficiency as demand and technology change. Picking the right instance type, using serverless where it fits, and not over/under-provisioning.
**Design principles**:

| Principle | Description |
|---|---|
| **Democratize advanced technologies** | Advanced technologies become services, so you can focus more on product development. |
| **Go global in minutes** | Easy deployment in multiple regions. |
| **Use serverless architectures** | Avoid the burden of managing servers. |
| **Experiment more often** | Easy to carry out comparative testing. |
| **Mechanical sympathy** | Be aware of all AWS services. |

## 5. Cost Optimization
- **Running systems to deliver business value at the lowest price.** Paying only for what you need, choosing the right pricing models, and turning off waste.
**Design principles**:

| Principle | Description |
|---|---|
| **Adopt a consumption model** | Pay only for what you use. |
| **Measure overall efficiency** | Use CloudWatch. |
| **Stop spending money on data center operations** | AWS does the infrastructure part and enables the customer to focus on organization projects. |
| **Analyze and attribute expenditure** | Accurate identification of system usage and costs helps measure return on investment (ROI). Make sure to use tags. |
| **Use managed and application level services to reduce cost of ownership** | As managed services operate at cloud scale, they can offer a lower cost per transaction or service. |

> **Careful, Cost Optimization vs. Performance Efficiency**: Cost = *spending less*. Performance = *using the right, well-sized resources*. They overlap (right-sizing saves money) but the exam asks which the scenario emphasizes.

## 6. Sustainability
- The newest pillar: **reducing the environmental impact** of running cloud workloads, using energy efficiently, maximizing utilization, and choosing efficient options so you consume fewer resources.
**Design principles**:

| Principle | Description |
|---|---|
| **Understand your impact** | Establish performance indicators, evaluate improvements. |
| **Establish sustainability goals** | Set long-term goals for each workload, model return on investment (ROI). |
| **Maximize utilization** | Right size each workload to maximize the energy efficiency of the underlying hardware and minimize idle resources. |
| **Anticipate and adopt new, more efficient hardware and software offerings** | Design for flexibility to adopt new technologies over time. |
| **Use managed services** | Shared services reduce the amount of infrastructure. Managed services help automate sustainability best practices, such as moving infrequently accessed data to cold storage and adjusting compute capacity. |
| **Reduce the downstream impact of your cloud workloads** | Reduce the amount of energy or resources required to use your services. |

# AWS Well-Architected Tool
- A free tool to review your architectures against the 6 pillars of the Well-Architected Framework and adopt architectural best practices.
- It asks you a few questions for each pillar and, based on the answers you provide, it tells you the risks.

> Exam tip: Review a workload against the 6 pillars → **Well-Architected Tool** (free).

# AWS Customer Carbon Footprint Tool
- Track, measure, review, and forecast the carbon emissions generated from your AWS usage.
- Helps you meet your own sustainability goals.

Next Page: [AWS CAF and Ecosystem](AWS-CAF-and-Ecosystem.md)
