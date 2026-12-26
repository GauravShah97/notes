# Amazon Elastic Compute Cloud
- EC2 is one of the most popular AWS offerings, providing us Infrastructure as a Service (IaaS).
- It mainly consists of the capability of:
  - Renting virtual machines (EC2).
  - Storing data on virtual drives (EBS: Elastic Block Store).
  - Distributing load across machines (ELB: Elastic Load Balancing).
  - Scaling the services using an Auto Scaling Group (ASG).

# EC2 sizing & configuration options
- **Operating System (OS)**: Linux, Windows or Mac OS.
- How much compute power & cores (CPU).
- How much random-access memory (RAM).
- How much storage space:
  - Network-attached (EBS & EFS: Elastic File System).
  - Hardware (EC2 Instance Store).
- **Network card**: speed of the card, Public IP address.
- **Firewall rules**: security group.
- **Bootstrap script (configure at first launch)**: EC2 User Data.

# EC2 User Data
- EC2 allows us to bootstrap (launch commands when a machine starts) our instances using an EC2 User Data script.
- That script is only run once, at the instance's first start, with root user level access.
- EC2 User Data is used to automate boot tasks such as:
  - Installing updates or installing software
  - Downloading common files from the internet

# EC2 Instance Naming
- There are different types of EC2 instances that are optimized for different use cases. See [EC2 instance types](https://aws.amazon.com/ec2/instance-types/).
- AWS has the following naming convention: m5.2xlarge
  - **m**: instance class.
  - **5**: generation (AWS improves them over time).
  - **2xlarge**: size within the instance class.

# EC2 Instance Types
## General Purpose
- General Purpose instances are great for a diversity of workloads, as they have a good balance between compute, memory and networking.
- **Use case**: web servers or code repositories.

## Compute, Memory and Storage Optimized
| Type | Great for | Use cases |
|---|---|---|
| **Compute Optimized** | Compute-intensive tasks that require high-performance processors. | Batch processing workloads, media transcoding, high-performance web servers, high-performance computing (HPC), scientific modeling & machine learning, dedicated gaming servers. |
| **Memory Optimized** | Fast performance for workloads that process large data sets in memory. | High-performance relational/non-relational databases, distributed web-scale cache stores, in-memory databases optimized for BI (business intelligence), applications performing real-time processing of big unstructured data. |
| **Storage Optimized** | Storage-intensive tasks that require high, sequential read and write access to large data sets on local storage. | High-frequency online transaction processing (OLTP) systems, relational & NoSQL databases, cache for in-memory databases (for example, Redis), data warehousing applications, distributed file systems. |

> Exam tip: Batch processing, HPC, gaming servers → **Compute Optimized**. In-memory databases or caches → **Memory Optimized**. High-frequency OLTP or data warehousing on local storage → **Storage Optimized**.

# EC2 Instance Connect
- EC2 Instance Connect allows you to connect to your EC2 instance within your browser.
- We do not need to provide any SSH key externally. We just need to make sure port 22 is open for connection, as it uses a temporary SSH key uploaded onto EC2 by AWS.

Next Page: [EC2 Instances Purchasing Options](EC2-Purchasing-Options.md)
