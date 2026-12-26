# Docker

- Docker is a software development platform to deploy apps. It works with any language, any OS, any technology.
- These apps are packaged in containers that can be run on any OS.
- Apps run the same, regardless of where they're run i.e. no compatibility issues / predictable behavior.
- Docker makes it easier to maintain and deploy applications.
- Scale containers up and down very quickly (seconds).

## Docker versus Virtual Machines
- Docker is "sort of" a virtualization technology, but not exactly.
- Resources are shared with the host => many containers on one server.

# Elastic Container Service
- ECS is used to launch Docker containers on AWS EC2 instances.
- It has integrations with the Application Load Balancer.
- **Responsibility**: User must provision & maintain the infrastructure (the EC2 instances). AWS takes care of starting / stopping containers.

# Fargate
- Fargate also launches Docker containers on AWS but it is a serverless offering.
- You do not provision the infrastructure (no EC2 instances to manage).
- AWS just runs containers for you based on the CPU / RAM you need.

# Elastic Container Registry
- ECR is a private Docker registry on AWS.
- This is where you store your Docker images so they can be run by ECS or Fargate.

# Elastic Kubernetes Service
- EKS allows you to launch managed Kubernetes clusters on AWS.
- **Main advantage of Kubernetes**: Kubernetes is cloud-agnostic.

> Exam tip: Run containers without managing servers → **Fargate**. Containers on EC2 instances you manage → **ECS**. Store Docker images → **ECR**. Kubernetes, or a cloud-agnostic setup → **EKS**.

# AWS Batch
- AWS Batch is a fully managed batch processing service at any scale. It can efficiently run 100,000s of computing batch jobs on AWS.
- Batch will dynamically launch EC2 instances or Spot Instances and provision the right amount of compute / memory.
- Batch jobs are defined as Docker images and run on ECS, EKS or Fargate.
- Helpful for cost optimization and focusing less on the infrastructure.

# Amazon Lightsail
- Amazon Lightsail provides virtual servers, storage, databases, and networking with low & predictable pricing.
- It is a simpler alternative to using EC2, RDS, ELB, EBS, Route 53 etc. and is great for people with little cloud experience!
- It has high availability but no auto-scaling and limited AWS integrations.

## Use Cases
- Simple web applications (has templates for LAMP, Nginx, MEAN, Node.js…).
- Websites (templates for WordPress, Magento, Plesk, Joomla).
- Dev / Test environment.

> Exam tip: A simple website or WordPress for someone with little cloud experience, at a predictable price → **Lightsail**.

Next Page: [Serverless Offerings](Serverless-Offerings.md)
