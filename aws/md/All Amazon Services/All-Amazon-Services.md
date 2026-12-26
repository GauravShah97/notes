# [Cloud Computing](../Cloud%20Computing/Cloud-Computing.md)
| Service | What it does | Tags |
|---|---|---|
| **[IaaS](../Cloud%20Computing/Cloud-Computing-Types.md#infrastructure-as-a-service-iaas)** | Building blocks for cloud IT: networking, computers, storage, highest flexibility (e.g., EC2). | Concept |
| **[PaaS](../Cloud%20Computing/Cloud-Computing-Types.md#platform-as-a-service-paas)** | No infrastructure to manage, focus on deploying your applications (e.g., Elastic Beanstalk). | Concept |
| **[SaaS](../Cloud%20Computing/Cloud-Computing-Types.md#software-as-a-service-saas)** | Completed product run and managed by the provider (e.g., Rekognition). | Concept |
| **[Deployment Models](../Cloud%20Computing/Cloud-Computing.md#the-deployment-models-of-the-cloud)** | Private, public and hybrid cloud. | Concept |
| **[Regions](../Cloud%20Computing/AWS-Basic-Concepts.md#aws-regions)** | Clusters of data centers around the world, most AWS services are region-scoped. | Concept |
| **[Availability Zones](../Cloud%20Computing/AWS-Basic-Concepts.md#aws-availability-zones)** | Isolated data centers in a region (usually 3, min 3, max 6), linked by low-latency networking. | Concept |
| **[Edge Locations](../Cloud%20Computing/AWS-Basic-Concepts.md#aws-points-of-presence-edge-locations)** | 400+ Points of Presence that deliver content to users with lower latency. | Concept |
| **[Shared Responsibility Model](../Cloud%20Computing/AWS-Basic-Concepts.md#shared-responsibility-model)** | AWS is responsible for security of the cloud, the customer for security in the cloud. | Concept |
| **[Acceptable Use Policy](../Cloud%20Computing/AWS-Basic-Concepts.md#aws-acceptable-use-policy)** | No illegal, harmful or offensive use, security violations, network abuse or message abuse. | Concept |

# [IAM](../IAM/Identity-and-Access-Management.md)
| Service | What it does | Tags |
|---|---|---|
| **[Users](../IAM/Identity-and-Access-Management.md#iam-components)** | Mapped to a physical user, has a password for the AWS Console. | Global |
| **[Groups](../IAM/Identity-and-Access-Management.md#iam-components)** | Contain users only. | Global |
| **[Policies](../IAM/Identity-and-Access-Management.md#iam-permissions)** | JSON documents that outline permissions for users or groups. | Global |
| **[Roles](../IAM/Identity-and-Access-Management.md#iam-roles-for-services)** | For EC2 instances or AWS services. | Global |
| **[Security](../IAM/Identity-and-Access-Management.md#multi-factor-authentication-mfa)** | MFA + Password Policy. | Feature |
| **[AWS CLI](../IAM/Accessing-AWS.md#aws-cli)** | Manage your AWS services using the command line. | Tool |
| **[AWS SDK](../IAM/Accessing-AWS.md#aws-software-development-kit-aws-sdk)** | Manage your AWS services using a programming language. | Tool |
| **[CloudShell](../IAM/Accessing-AWS.md#aws-cloudshell)** | Browser-based terminal in the console with the AWS CLI preinstalled. | Region |
| **[Access Keys](../IAM/Accessing-AWS.md)** | Access AWS using the CLI or SDK. | Global |
| **[Audit](../IAM/Identity-and-Access-Management.md#iam-security-tools)** | IAM Credentials Report & IAM Access Advisor. | Feature |
| **[Root User](../IAM/Identity-and-Access-Management.md#root-user-privileges)** | Account owner, some actions can be performed only by the root user. | Global |

# [Elastic Compute Cloud](../Elastic%20Compute%20Cloud/Amazon-EC2.md)
| Service | What it does | Tags |
|---|---|---|
| **[EC2](../Elastic%20Compute%20Cloud/Amazon-EC2.md)** | Virtual machines in the cloud, Infrastructure as a Service (IaaS). | AZ, Self-managed |
| **[User Data](../Elastic%20Compute%20Cloud/Amazon-EC2.md#ec2-user-data)** | Bootstrap script that runs once at the first start of an instance. | Feature |
| **[Instance Connect](../Elastic%20Compute%20Cloud/Amazon-EC2.md#ec2-instance-connect)** | Connect to your instance within your browser, using a temporary SSH key. | Feature |
| **[General Purpose](../Elastic%20Compute%20Cloud/Amazon-EC2.md#general-purpose)** | Balance between compute, memory and networking. | Feature |
| **[Compute Optimized](../Elastic%20Compute%20Cloud/Amazon-EC2.md#compute-memory-and-storage-optimized)** | Compute-intensive tasks that require high-performance processors. | Feature |
| **[Memory Optimized](../Elastic%20Compute%20Cloud/Amazon-EC2.md#compute-memory-and-storage-optimized)** | Large data sets processed in memory. | Feature |
| **[Storage Optimized](../Elastic%20Compute%20Cloud/Amazon-EC2.md#compute-memory-and-storage-optimized)** | High, sequential read and write access to large data sets on local storage. | Feature |
| **[On-Demand](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#1-ec2-on-demand)** | Pay for what you use, highest cost, no commitment. | Pricing |
| **[Reserved Instances](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#2-reserved-instances)** | 1 or 3 year reservation for steady-state usage. | Pricing |
| **[Convertible Reserved Instances](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#3-convertible-reserved-instances)** | Reserved Instances where you can change the instance type, family, OS, scope and tenancy. | Pricing |
| **[Savings Plans](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#4-ec2-savings-plans)** | Commit to a usage amount for 1 or 3 years, up to 72% discount. | Pricing |
| **[Spot Instances](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#5-ec2-spot-instances)** | Most cost-efficient (up to 90% discount), but can be lost at any time. | Pricing |
| **[Dedicated Hosts](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#6-ec2-dedicated-hosts)** | A physical server fully dedicated to you, most expensive. | AZ, Self-managed |
| **[Dedicated Instances](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#7-dedicated-instances)** | Instances running on hardware dedicated to you, no control over instance placement. | Pricing |
| **[Capacity Reservations](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md#8-ec2-capacity-reservations)** | Reserve capacity in a specific AZ for any duration, no billing discount. | AZ |
| **[Security Groups](../Elastic%20Compute%20Cloud/EC2-Security.md#security-group-working)** | Firewall that controls inbound and outbound traffic to EC2 instances. | Region |
| **[Classic Ports](../Elastic%20Compute%20Cloud/EC2-Security.md#classic-ports-to-know)** | 22 SSH and SFTP, 21 FTP, 80 HTTP, 443 HTTPS, 3389 RDP. | Concept |
| **[SSH](../Elastic%20Compute%20Cloud/EC2-Security.md#accessing-ec2-using-ssh)** | Connect to your EC2 instance from a terminal. | Concept |
| **[AMI](../Elastic%20Compute%20Cloud/AMI-and-Image-Builder.md#ami-process-from-an-ec2-instance)** | Customization of an EC2 instance, used to launch pre-configured instances faster. | Region |
| **[EC2 Image Builder](../Elastic%20Compute%20Cloud/AMI-and-Image-Builder.md#ec2-image-builder)** | Automate the creation, testing and distribution of AMIs. | Region, Managed |

# [EC2 Instance Storage](../EC2%20Instance%20Storage/EBS-Volume.md)
| Service | What it does | Tags |
|---|---|---|
| **[EBS Volume](../EC2%20Instance%20Storage/EBS-Volume.md#ebs-volume-features)** | Network drive attached to one instance at a time, locked to an AZ. | AZ, Managed |
| **[EBS Snapshots](../EC2%20Instance%20Storage/EBS-Volume.md#ebs-snapshots)** | Backup of an EBS volume at a point in time. | Region |
| **[EBS Snapshot Archive](../EC2%20Instance%20Storage/EBS-Volume.md#ebs-snapshot-archive)** | Move a snapshot to an archive tier that is up to 75% cheaper. | Region |
| **[Recycle Bin](../EC2%20Instance%20Storage/EBS-Volume.md#recycle-bin-for-ebs-snapshots)** | Retain deleted snapshots so you can recover them. | Region |
| **[Instance Store](../EC2%20Instance%20Storage/EBS-Volume.md#ec2-instance-store)** | High-performance hardware disk, data is lost if the instance stops. | AZ |
| **[EFS](../EC2%20Instance%20Storage/EFS-and-FSx.md#efs-elastic-file-system)** | Managed network file system (NFS) mountable on many instances across AZs. | Region, Serverless |
| **[EFS-IA](../EC2%20Instance%20Storage/EFS-and-FSx.md#efs-infrequent-access-efs-ia)** | Cost-optimized storage tier for files not accessed every day. | Region |
| **[FSx](../EC2%20Instance%20Storage/EFS-and-FSx.md#amazon-fsx)** | Launch third-party high-performance file systems on AWS. | Region, Managed |
| **[FSx for Windows File Server](../EC2%20Instance%20Storage/EFS-and-FSx.md#amazon-fsx-for-windows-file-server)** | Fully managed Windows file system share. | Region, Managed |
| **[FSx for Lustre](../EC2%20Instance%20Storage/EFS-and-FSx.md#amazon-fsx-for-lustre)** | Parallel distributed file system for large-scale computing. | AZ, Managed |

# [ELB and ASG](../ELB%20and%20ASG/Scalability-and-Elasticity.md)
| Service | What it does | Tags |
|---|---|---|
| **[Scalability](../ELB%20and%20ASG/Scalability-and-Elasticity.md#scalability)** | Handle a greater load by adapting, vertically or horizontally. | Concept |
| **[Elasticity](../ELB%20and%20ASG/Scalability-and-Elasticity.md#elasticity)** | Scale out and in automatically to match the load, pay only for what you use. | Concept |
| **[Agility](../ELB%20and%20ASG/Scalability-and-Elasticity.md#agility)** | New IT resources are only a click away. | Concept |
| **[High Availability](../ELB%20and%20ASG/Scalability-and-Elasticity.md#high-availability)** | Run your application in at least two AZs to survive a data center loss. | Concept |
| **[Elastic Load Balancer](../ELB%20and%20ASG/ELB-and-ASG.md#elastic-load-balancer)** | Forwards traffic to multiple servers downstream. | Region, Managed |
| **[Auto Scaling Group](../ELB%20and%20ASG/ELB-and-ASG.md#auto-scaling-group)** | Add or remove EC2 instances automatically to match the load. | Region |
| **[Scaling Strategies](../ELB%20and%20ASG/ELB-and-ASG.md#auto-scaling-groups-scaling-strategies)** | Manual, dynamic (simple, target tracking, scheduled) and predictive scaling. | Concept |

# [Other Compute Options](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md)
| Service | What it does | Tags |
|---|---|---|
| **[Docker](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#docker)** | Software platform to package applications into containers. | Concept |
| **[ECS](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#elastic-container-service)** | Launch Docker containers on AWS, you provision and maintain the EC2 instances. | Region, Self-managed (EC2 launch type) |
| **[Fargate](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#fargate)** | Launch Docker containers on AWS without provisioning the infrastructure. | Region, Serverless |
| **[ECR](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#elastic-container-registry)** | Private Docker image registry on AWS. | Region, Serverless |
| **[EKS](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#elastic-kubernetes-service)** | Managed Kubernetes clusters on AWS. | Region, Managed |
| **[Batch](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#aws-batch)** | Run batch jobs as Docker images on managed compute. | Region, Managed |
| **[Lightsail](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md#amazon-lightsail)** | Simple virtual servers, databases and networking for people with little cloud experience. | AZ, Self-managed |
| **[Serverless](../Other%20Compute%20Options/Serverless-Offerings.md#serverless)** | Developers don't manage servers, they just deploy code or functions. | Concept |
| **[Lambda](../Other%20Compute%20Options/Serverless-Offerings.md#aws-lambda-function-as-a-service)** | Virtual functions, run on demand, no servers to manage. | Region, Serverless |
| **[API Gateway](../Other%20Compute%20Options/Serverless-Offerings.md#amazon-api-gateway)** | Build serverless APIs, often used with Lambda. | Region, Serverless |
| **[Batch vs Lambda](../Other%20Compute%20Options/Serverless-Offerings.md#batch-vs-lambda)** | Compare time limits, runtime and storage. | Concept |

# [S3](../S3/Amazon-S3.md)
| Service | What it does | Tags |
|---|---|---|
| **[S3](../S3/Amazon-S3.md)** | Object storage in buckets, infinitely scaling storage. | Region, Serverless |
| **[Buckets](../S3/Amazon-S3.md#s3-bucket-naming)** | Globally unique name, defined at the region level. | Region |
| **[Objects](../S3/Amazon-S3.md#amazon-s3-objects)** | Files identified by a key, up to 5 TB each. | Feature |
| **[Use Cases](../S3/Amazon-S3.md#amazon-s3-use-cases)** | Backup, disaster recovery, archive, static websites, big data and more. | Concept |
| **[Security](../S3/S3-Security.md#user-based)** | User-based (IAM policies) and resource-based (bucket policies, ACLs) access. | Feature |
| **[Block Public Access](../S3/S3-Security.md#block-public-access)** | Setting to prevent the bucket and its objects from being public. | Feature |
| **[Encryption](../S3/S3-Security.md#s3-encryption)** | Server-side (default) and client-side encryption of objects. | Feature |
| **[Access Analyzer for S3](../S3/S3-Security.md#iam-access-analyzer-for-s3)** | Ensure only intended people have access to your buckets. | Region |
| **[Static Website Hosting](../S3/S3-Features.md#amazon-s3-static-website-hosting)** | Host a static website on the internet. | Feature |
| **[Versioning](../S3/S3-Features.md#amazon-s3-versioning)** | Keep multiple versions of an object, protect against unintended deletes. | Feature |
| **[Replication](../S3/S3-Features.md#amazon-s3-replication-crr--srr)** | Asynchronous copy of objects across regions (CRR) or in the same region (SRR). | Feature |
| **[Storage Gateway](../S3/S3-Features.md#aws-storage-gateway)** | Bridge between on-premises data and cloud storage. | Region |
| **[Durability and Availability](../S3/S3-Storage-Classes.md#s3-durability-and-availability)** | 11 9's durability for all classes, availability varies by class. | Concept |
| **[Standard](../S3/S3-Storage-Classes.md#s3-standard-general-purpose)** | General purpose storage for frequently accessed data. | Region |
| **[Standard-IA](../S3/S3-Storage-Classes.md#amazon-s3-standard-infrequent-access-s3-standard-ia)** | Infrequently accessed data that needs rapid access, lower cost. | Region |
| **[One Zone-IA](../S3/S3-Storage-Classes.md#amazon-s3-one-zone-infrequent-access-s3-one-zone-ia)** | Infrequent access data in a single AZ, data is lost if the AZ is destroyed. | AZ |
| **[Glacier Instant Retrieval](../S3/S3-Storage-Classes.md#amazon-s3-glacier-instant-retrieval)** | Archive with millisecond retrieval, minimum storage duration of 90 days. | Region |
| **[Glacier Flexible Retrieval](../S3/S3-Storage-Classes.md#amazon-s3-glacier-flexible-retrieval-formerly-amazon-s3-glacier)** | Archive with retrieval in minutes to hours, minimum duration of 90 days. | Region |
| **[Glacier Deep Archive](../S3/S3-Storage-Classes.md#amazon-s3-glacier-deep-archive)** | Lowest cost archive, retrieval in hours, minimum duration of 180 days. | Region |
| **[Intelligent-Tiering](../S3/S3-Storage-Classes.md#s3-intelligent-tiering)** | Moves objects between tiers automatically based on usage. | Region |
| **[Express One Zone](../S3/S3-Storage-Classes.md#s3-express-one-zone)** | Single-digit millisecond latency storage in one AZ. | AZ |

# [Databases](../Databases/Databases.md)
| Service | What it does | Tags |
|---|---|---|
| **[RDS](../Databases/Relational-Databases.md#amazon-relational-database-service-rds)** | Managed relational databases using SQL. | Region, Managed |
| **[Aurora](../Databases/Relational-Databases.md#amazon-aurora)** | AWS-optimized relational database, compatible with MySQL and PostgreSQL. | Region, Managed |
| **[Aurora Serverless](../Databases/Relational-Databases.md#amazon-aurora-serverless)** | Automated database instantiation and auto-scaling based on usage. | Region, Serverless |
| **[RDS Deployment Models](../Databases/Relational-Databases.md#rds-deployment-models)** | Read Replicas, Multi-AZ and Multi-Region. | Concept |
| **[DynamoDB](../Databases/NoSQL-Databases.md#dynamodb)** | Serverless, fully managed NoSQL key-value database. | Region, Serverless |
| **[DynamoDB Global Tables](../Databases/NoSQL-Databases.md#dynamodb-global-tables)** | Make a table accessible with low latency in multiple regions. | Global, Serverless |
| **[DocumentDB](../Databases/NoSQL-Databases.md#amazon-documentdb-with-mongodb-compatibility)** | Managed document database compatible with MongoDB. | Region, Managed |
| **[ElastiCache](../Databases/Caching.md#amazon-elasticache)** | Managed Redis or Memcached in-memory cache. | Region, Managed |
| **[DAX](../Databases/Caching.md#dynamodb-accelerator-dax)** | In-memory cache for DynamoDB, microsecond latency. | Region, Managed |
| **[Redshift](../Databases/Analytics-Services.md#redshift-overview)** | Data warehouse for analytics (OLAP). | Region, Managed |
| **[Redshift Serverless](../Databases/Analytics-Services.md#redshift-serverless)** | Run analytics without managing a data warehouse cluster. | Region, Serverless |
| **[EMR](../Databases/Analytics-Services.md#amazon-emr-elastic-mapreduce)** | Hadoop clusters for big data processing. | Region, Managed |
| **[Athena](../Databases/Analytics-Services.md#amazon-athena)** | Serverless SQL queries on data in S3. | Region, Serverless |
| **[Quick Sight](../Databases/Analytics-Services.md#amazon-quick-sight)** | Serverless machine learning-powered business intelligence service. | Region, Serverless |
| **[Glue](../Databases/Analytics-Services.md#aws-glue)** | Managed extract, transform and load (ETL) service. | Region, Serverless |
| **[Neptune](../Databases/Other-Database-Services.md#amazon-neptune)** | Fully managed graph database. | Region, Managed |
| **[Timestream](../Databases/Other-Database-Services.md#amazon-timestream)** | Fully managed time series database. | Region, Serverless |
| **[Managed Blockchain](../Databases/Other-Database-Services.md#amazon-managed-blockchain)** | Build applications where multiple parties transact without a central authority. | Region, Managed |
| **[DMS](../Databases/Other-Database-Services.md#dms-database-migration-service)** | Quickly and securely migrate databases to AWS. | Region, Managed |

# [VPC and Networking](../VPC%20and%20Networking/Networking-Basics.md)
| Service | What it does | Tags |
|---|---|---|
| **[VPC](../VPC%20and%20Networking/Networking-Basics.md#virtual-private-cloud-vpc)** | Virtual Private Cloud, a private network to deploy your resources (regional resource). | Region |
| **[Subnets](../VPC%20and%20Networking/Networking-Basics.md#subnets)** | Tied to an AZ, network partition of the VPC. | AZ |
| **[Internet Gateway](../VPC%20and%20Networking/Networking-Basics.md#internet-gateways)** | At the VPC level, provides internet access. | Region |
| **[NAT Gateway / Instances](../VPC%20and%20Networking/Networking-Basics.md#nat-network-address-translation-gateways-and-nat-instances)** | Give internet access to private subnets. | AZ, Managed (NAT Gateway), Self-managed (NAT Instance) |
| **[Route Tables](../VPC%20and%20Networking/Route-Tables-NACL-and-Security-Groups.md#route-tables)** | Rules that tell traffic leaving a subnet where to go next (destination and target). | Region |
| **[NACL](../VPC%20and%20Networking/Route-Tables-NACL-and-Security-Groups.md#nacl-network-acl)** | Stateless, subnet rules for inbound and outbound. | Region |
| **[Security Groups](../VPC%20and%20Networking/Route-Tables-NACL-and-Security-Groups.md#difference-between-nacl-and-sg)** | Stateful, operate at the EC2 instance level or ENI. | Region |
| **[VPC Peering](../VPC%20and%20Networking/VPC-Services.md#vpc-peering)** | Connect two VPCs with non-overlapping IP ranges, non-transitive. | Feature |
| **[Elastic IP](../VPC%20and%20Networking/Networking-Basics.md#elastic-ip)** | Fixed public IPv4, charged per hour whether or not it's attached. | Region |
| **[VPC Endpoints](../VPC%20and%20Networking/VPC-Services.md#vpc-endpoints)** | Provide private access to AWS services within the VPC. | Region |
| **[PrivateLink](../VPC%20and%20Networking/VPC-Services.md#aws-privatelink-vpc-endpoint-services)** | Privately connect to a service in a 3rd party VPC. | Region |
| **[VPC Flow Logs](../VPC%20and%20Networking/VPC-Services.md#vpc-flow-logs)** | Network traffic logs. | Region |
| **[Site-to-Site VPN](../VPC%20and%20Networking/Hybrid-Cloud-Connection.md#site-to-site-vpn)** | VPN over the public internet between an on-premises data center and AWS. | Region, Managed |
| **[Client VPN](../VPC%20and%20Networking/Hybrid-Cloud-Connection.md#aws-client-vpn)** | OpenVPN connection from your computer into your VPC. | Region, Managed |
| **[Direct Connect](../VPC%20and%20Networking/Hybrid-Cloud-Connection.md#direct-connect-dx)** | Direct private connection to AWS. | Region, Managed |
| **[Transit Gateway](../VPC%20and%20Networking/Hybrid-Cloud-Connection.md#transit-gateway)** | Connect thousands of VPCs and on-premises networks together. | Region, Managed |

# [Global Infrastructure](../Global%20Infrastructure/AWS-Global-Infrastructure.md)
| Service | What it does | Tags |
|---|---|---|
| **[Global Infrastructure](../Global%20Infrastructure/AWS-Global-Infrastructure.md#global-aws-infrastructure)** | Regions, Availability Zones and edge locations. | Concept |
| **[Route 53](../Global%20Infrastructure/Global-Applications.md#route-53-global-dns)** | Managed, highly available DNS and domain registrar. | Global, Serverless |
| **[CloudFront](../Global%20Infrastructure/Global-Applications.md#cloudfront-global-content-delivery-network-cdn)** | Content Delivery Network (CDN) that caches content at edge locations. | Global, Serverless |
| **[S3 Transfer Acceleration](../Global%20Infrastructure/Global-Applications.md#s3-transfer-acceleration)** | Speed up transfers to a bucket through edge locations. | Global |
| **[Global Accelerator](../Global%20Infrastructure/Global-Applications.md#aws-global-accelerator)** | Improve global application availability and performance using the AWS network. | Global, Managed |
| **[Outposts](../Global%20Infrastructure/Other-Global-Applications.md#aws-outposts)** | AWS-managed server racks in your own data center. | On-premises, Managed |
| **[Wavelength](../Global%20Infrastructure/Other-Global-Applications.md#aws-wavelength)** | AWS infrastructure inside 5G networks, for ultra-low latency. | AZ |
| **[Local Zones](../Global%20Infrastructure/Other-Global-Applications.md#aws-local-zones)** | Extend a region closer to end users for low latency. | AZ |

# [Deploying and Managing Infrastructure at Scale](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md)
| Service | What it does | Tags |
|---|---|---|
| **[CloudFormation](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md#cloudformation)** | Declarative way of outlining your AWS infrastructure (Infrastructure as Code). | Region |
| **[CDK](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md#aws-cdk)** | Define your infrastructure using a programming language. | Tool |
| **[Infrastructure Composer](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md#aws-infrastructure-composer)** | Visually design and build serverless applications on a canvas. | Tool |
| **[Systems Manager (SSM)](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md#systems-manager-ssm-hybrid)** | Manage your fleet of EC2 and on-premises systems at scale. | Region |
| **[SSM Session Manager](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md#systems-manager-ssm-session-manager)** | Start a secure shell on your instances without SSH access or open ports. | Region |
| **[SSM Parameter Store](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/CloudFormation-and-Systems-Manager.md#systems-manager-parameter-store)** | Secure storage for configuration and secrets. | Region |
| **[Elastic Beanstalk](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/Developer-Services.md#elastic-beanstalk)** | Developer-centric view of deploying an application on AWS. | Region, Managed |
| **[CodeDeploy](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/Developer-Services.md#aws-codedeploy-hybrid)** | Automate application deployments to EC2 and on-premises servers. | Region |
| **[CodeCommit](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/Developer-Services.md#codecommit)** | Git repositories in the cloud. | Region |
| **[CodeBuild](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/Developer-Services.md#codebuild)** | Build and test code in the cloud. | Region, Serverless |
| **[CodePipeline](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/Developer-Services.md#codepipeline)** | Orchestrate the steps from code to production. | Region |
| **[CodeArtifact](../Deploying%20and%20Managing%20Infrastructure%20at%20Scale/Developer-Services.md#codeartifact)** | Store and retrieve software packages and dependencies. | Region |

# [Cloud Integration](../Cloud%20Integration/Cloud-Integrations.md)
| Service | What it does | Tags |
|---|---|---|
| **[SQS](../Cloud%20Integration/Cloud-Integrations.md#simple-queue-service-amazon-sqs)** | Fully managed message queue to decouple applications. | Region, Serverless |
| **[Kinesis Data Streams](../Cloud%20Integration/Cloud-Integrations.md#amazon-kinesis-data-streams)** | Collect and process large streams of data in real time. | Region, Managed |
| **[Data Firehose](../Cloud%20Integration/Cloud-Integrations.md#amazon-data-firehose)** | Load streaming data into S3, Redshift and other destinations. | Region, Serverless |
| **[SNS](../Cloud%20Integration/Cloud-Integrations.md#simple-notification-service-amazon-sns)** | Send one message to many receivers (pub/sub). | Region, Serverless |
| **[Amazon MQ](../Cloud%20Integration/Cloud-Integrations.md#amazon-mq)** | Managed message broker for ActiveMQ and RabbitMQ. | Region, Managed |
| **[Step Functions](../Cloud%20Integration/Cloud-Integrations.md#aws-step-functions)** | Build serverless visual workflows to orchestrate Lambda functions. | Region, Serverless |

# [Cloud Monitoring](../Cloud%20Monitoring/Cloud-Monitoring.md)
| Service | What it does | Tags |
|---|---|---|
| **[CloudWatch Metrics](../Cloud%20Monitoring/CloudWatch-Services.md#cloudwatch-metrics)** | Metrics for every service in AWS. | Region |
| **[CloudWatch Alarms](../Cloud%20Monitoring/CloudWatch-Services.md#cloudwatch-alarms)** | Trigger notifications for any metric. | Region |
| **[CloudWatch Logs](../Cloud%20Monitoring/CloudWatch-Services.md#cloudwatch-logs)** | Collect, monitor and analyze log data. | Region |
| **[EventBridge](../Cloud%20Monitoring/CloudWatch-Services.md#cloudwatch-events-eventbridge)** | React to events in AWS or schedule them. | Region, Serverless |
| **[CloudTrail](../Cloud%20Monitoring/Other-Monitoring-Services.md#aws-cloudtrail)** | Governance, compliance and audit of API calls in your account. | Region |
| **[CloudTrail Insights](../Cloud%20Monitoring/Other-Monitoring-Services.md#cloudtrail-insights)** | Detect unusual activity in your account. | Region |
| **[X-Ray](../Cloud%20Monitoring/Other-Monitoring-Services.md#aws-x-ray)** | Trace requests through your application to find issues. | Region |
| **[Health Dashboard: Service History](../Cloud%20Monitoring/Other-Monitoring-Services.md#aws-health-dashboard-service-history)** | Status of all AWS services across all regions. | Global |
| **[Health Dashboard: Your Account](../Cloud%20Monitoring/Other-Monitoring-Services.md#aws-health-dashboard-your-account)** | Alerts and guidance for events affecting your resources. | Global |

# [Machine Learning](../Machine%20Learning/Machine-Learning.md)
| Service | What it does | Tags |
|---|---|---|
| **[Rekognition](../Machine%20Learning/Machine-Learning.md#amazon-rekognition)** | Find objects, people, text and scenes in images and videos. | Region, Serverless |
| **[Transcribe](../Machine%20Learning/Machine-Learning.md#amazon-transcribe)** | Convert speech to text. | Region, Serverless |
| **[Polly](../Machine%20Learning/Machine-Learning.md#amazon-polly)** | Convert text to speech. | Region, Serverless |
| **[Translate](../Machine%20Learning/Machine-Learning.md#amazon-translate)** | Natural and accurate language translation. | Region, Serverless |
| **[Lex](../Machine%20Learning/Machine-Learning.md#amazon-lex)** | Build chatbots with speech recognition and natural language understanding. | Region, Serverless |
| **[Connect](../Machine%20Learning/Machine-Learning.md#amazon-connect)** | Cloud contact center. | Region, Serverless |
| **[Comprehend](../Machine%20Learning/Machine-Learning.md#amazon-comprehend)** | Natural language processing to find insights in text. | Region, Serverless |
| **[SageMaker AI](../Machine%20Learning/Machine-Learning.md#amazon-sagemaker-ai)** | Build, train and deploy machine learning models. | Region, Managed |
| **[Kendra](../Machine%20Learning/Machine-Learning.md#amazon-kendra)** | ML-powered search engine. | Region, Managed |
| **[Personalize](../Machine%20Learning/Machine-Learning.md#amazon-personalize)** | Real-time personalized recommendations. | Region |
| **[Textract](../Machine%20Learning/Machine-Learning.md#amazon-textract)** | Detect text and data in documents. | Region, Serverless |

# [Other Services](../Other%20Services/Other-Services.md)
| Service | What it does | Tags |
|---|---|---|
| **[WorkSpaces](../Other%20Services/Other-Services.md#amazon-workspaces)** | Managed Desktops as a Service (DaaS), hosted in the cloud. | Region, Managed |
| **[AppStream 2.0](../Other%20Services/Other-Services.md#amazon-appstream-20)** | Stream a desktop application to a web browser, no need to install it. | Region, Managed |
| **[IoT Core](../Other%20Services/Other-Services.md#aws-iot-core)** | Connect IoT devices to the AWS cloud. | Region, Serverless |
| **[Amplify](../Other%20Services/Other-Services.md#aws-amplify)** | Develop and deploy scalable full-stack web and mobile applications. | Region |
| **[AppSync](../Other%20Services/Other-Services.md#aws-appsync)** | Store and sync data across mobile and web apps in real time (GraphQL). | Region, Serverless |
| **[Device Farm](../Other%20Services/Other-Services.md#aws-device-farm)** | Test web and mobile apps against real browsers and devices. | Region |
| **[Ground Station](../Other%20Services/Other-Services.md#aws-ground-station)** | Fully managed service to control satellite communications. | Region |
| **[Pinpoint](../Other%20Services/Other-Services.md#amazon-pinpoint)** | Scalable 2-way marketing communications (email, SMS, push, voice), support ended October 2026. | Region |
| **[Disaster Recovery Strategies](../Other%20Services/Disaster-Recovery.md)** | Backup and Restore, Pilot Light, Warm Standby and Multi-Site / Hot-Site. | Concept |
| **[Elastic Disaster Recovery (DRS)](../Other%20Services/Disaster-Recovery.md#aws-elastic-disaster-recovery-drs)** | Quickly and easily recover your physical, virtual and cloud servers. | Region |
| **[Backup](../Other%20Services/Disaster-Recovery.md#aws-backup)** | Centrally manage and automate backups across AWS services. | Region |
| **[Fault Injection Service (FIS)](../Other%20Services/Disaster-Recovery.md#aws-fault-injection-service-fis)** | Run chaos engineering experiments on your AWS workloads. | Region |
| **[Migration Strategies (7Rs)](../Other%20Services/Cloud-Migration.md#cloud-migration-strategies-the-7rs)** | Retire, Retain, Relocate, Rehost, Replatform, Repurchase, Refactor. | Concept |
| **[Application Migration Service (MGN)](../Other%20Services/Cloud-Migration.md#aws-application-migration-service-mgn)** | Lift-and-shift of servers to AWS. | Region |
| **[Migration Evaluator](../Other%20Services/Cloud-Migration.md#aws-migration-evaluator)** | Build a data-driven business case for migrating to AWS. | Tool |
| **[Migration Hub](../Other%20Services/Cloud-Migration.md#aws-migration-hub)** | Central location to track the progress of application migrations. | Region |

# [Security and Compliance](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md)
| Service | What it does | Tags |
|---|---|---|
| **[Shield Standard](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md#aws-shield-standard)** | Free, automatic DDoS protection against Layer 3/4 attacks for all customers. | Global |
| **[Shield Advanced](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md#aws-shield-advanced)** | Optional, protection against more sophisticated DDoS attacks, 24/7 Shield Response Team, cost protection. | Global |
| **[WAF](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md#aws-web-application-firewall-waf)** | Protects web applications from common web exploits (Layer 7), using a Web ACL. | Region, Global (with CloudFront) |
| **[Network Firewall](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md#aws-network-firewall)** | Protects your entire VPC, from Layer 3 to Layer 7. | Region, Managed |
| **[Firewall Manager](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md#aws-firewall-manager)** | Manage security rules in all accounts of an AWS Organization. | Region |
| **[KMS](../Security%20and%20Compliance/Encryption-and-Certificates.md#aws-key-management-service-kms)** | Manages the encryption keys for us. | Region |
| **[CloudHSM](../Security%20and%20Compliance/Encryption-and-Certificates.md#aws-cloudhsm)** | Dedicated hardware (HSM) for encryption, you manage your own keys. | Region, Managed |
| **[Certificate Manager (ACM)](../Security%20and%20Compliance/Encryption-and-Certificates.md#aws-certificate-manager-acm)** | Provision, manage and deploy SSL/TLS certificates for HTTPS. | Region |
| **[Secrets Manager](../Security%20and%20Compliance/Encryption-and-Certificates.md#aws-secrets-manager)** | Store secrets, with rotation of secrets every X days. | Region |
| **[GuardDuty](../Security%20and%20Compliance/Other-Security-Services.md#amazon-guardduty)** | Intelligent threat discovery using machine learning and anomaly detection. | Region |
| **[Inspector](../Security%20and%20Compliance/Other-Security-Services.md#amazon-inspector)** | Automated security assessments for EC2, container images and Lambda. | Region |
| **[Config](../Security%20and%20Compliance/Other-Security-Services.md#aws-config)** | Audit and record compliance and configuration changes of your resources. | Region |
| **[Macie](../Security%20and%20Compliance/Other-Security-Services.md#amazon-macie)** | Discover and protect sensitive data such as PII, using machine learning. | Region |
| **[Security Hub](../Security%20and%20Compliance/Other-Security-Services.md#aws-security-hub)** | Central security tool across several accounts, aggregates findings. | Region |
| **[Detective](../Security%20and%20Compliance/Other-Security-Services.md#amazon-detective)** | Investigate and find the root cause of security issues. | Region |
| **[Abuse](../Security%20and%20Compliance/Other-Security-Services.md#aws-abuse)** | Report AWS resources used for abusive or illegal purposes. | Program |
| **[Artifact](../Security%20and%20Compliance/Other-Security-Services.md#aws-artifact-not-really-a-service)** | On-demand access to AWS compliance documents and agreements. | Tool |
| **[IAM Access Analyzer](../Security%20and%20Compliance/Other-Security-Services.md#iam-access-analyzer)** | Find which resources are shared externally, outside the zone of trust. | Region |

# [Advanced Identity](../Advanced%20Identity/Advanced-Identity-Services.md)
| Service | What it does | Tags |
|---|---|---|
| **[STS](../Advanced%20Identity/Advanced-Identity-Services.md#aws-sts-security-token-service)** | Temporary, limited-privileges credentials to access AWS resources. | Global |
| **[Cognito](../Advanced%20Identity/Advanced-Identity-Services.md#amazon-cognito)** | Identity for web and mobile application users, with a database of users. | Region, Serverless |
| **[IAM Identity Center](../Advanced%20Identity/Advanced-Identity-Services.md#aws-iam-identity-center)** | Single sign-on for AWS accounts, business cloud applications and SAML 2.0 applications. | Region |
| **[Directory Services](../Advanced%20Identity/Advanced-Identity-Services.md#aws-directory-services)** | Integrate Microsoft Active Directory in AWS. | Region, Managed |

# [Account, Billing and Support](../Account%20Billing%20and%20Support/Account-Management.md)
| Service | What it does | Tags |
|---|---|---|
| **[Organizations](../Account%20Billing%20and%20Support/Account-Management.md#aws-organizations)** | Manage multiple AWS accounts, with consolidated billing. | Global |
| **[Organizational Units (OU)](../Account%20Billing%20and%20Support/Account-Management.md#organizational-units-ou)** | Group accounts in a hierarchy. | Global |
| **[SCP](../Account%20Billing%20and%20Support/Account-Management.md#1-service-control-policies-scp)** | Allow or deny actions for accounts in an OU. | Global |
| **[Control Tower](../Account%20Billing%20and%20Support/Account-Management.md#aws-control-tower)** | Set up and govern a secure multi-account environment. | Region |
| **[Resource Access Manager (RAM)](../Account%20Billing%20and%20Support/Account-Management.md#aws-resource-access-manager-aws-ram)** | Share AWS resources you own with other accounts. | Region |
| **[Service Catalog](../Account%20Billing%20and%20Support/Account-Management.md#aws-service-catalog)** | Let users launch only approved, pre-configured products. | Region |
| **[Free Plan](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#free-services--free-plan-in-aws)** | Free services and the free plan in AWS. | Pricing |
| **[Compute Pricing](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#compute-pricing)** | Pricing of EC2, Lambda, ECS and Fargate. | Pricing |
| **[Storage Pricing](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#storage-pricing)** | Pricing of S3, EFS and EBS. | Pricing |
| **[Database Pricing](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#database-pricing)** | Pricing of RDS. | Pricing |
| **[Content Delivery Pricing](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#content-delivery)** | Pricing of CloudFront. | Pricing |
| **[Network Costs](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#networking-costs-in-aws-per-gb-simplified)** | Data transfer costs per GB, simplified. | Pricing |
| **[Compute Optimizer](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#aws-compute-optimizer)** | Recommends optimal AWS resources to reduce cost and improve performance. | Tool |
| **[Right Sizing](../Account%20Billing%20and%20Support/AWS-Pricing-Models.md#aws-right-sizing)** | Match instance types and sizes to your workload at the lowest cost. | Concept |
| **[Consolidated Billing](../Account%20Billing%20and%20Support/Billing-and-Costing.md#consolidated-billing)** | Combined usage across accounts for volume discounts. | Feature |
| **[Tags and Resource Groups](../Account%20Billing%20and%20Support/Billing-and-Costing.md#tags)** | Organize and find your resources. | Feature |
| **[Pricing Calculator](../Account%20Billing%20and%20Support/Billing-and-Costing.md#pricing-calculator)** | Estimate the cost of your solution on AWS. | Tool |
| **[Billing Dashboard](../Account%20Billing%20and%20Support/Billing-and-Costing.md#1-billing-dashboard)** | High-level view of your costs. | Global |
| **[Cost Allocation Tags](../Account%20Billing%20and%20Support/Billing-and-Costing.md#2-cost-allocation-tags)** | Track costs at a detailed level using tags. | Feature |
| **[Cost and Usage Reports](../Account%20Billing%20and%20Support/Billing-and-Costing.md#3-cost-and-usage-reports)** | Most comprehensive set of cost and usage data. | Feature |
| **[Cost Explorer](../Account%20Billing%20and%20Support/Billing-and-Costing.md#4-cost-explorer)** | Visualize, understand and manage your costs and usage over time. | Global |
| **[Billing Alarms](../Account%20Billing%20and%20Support/Billing-and-Costing.md#1-billing-alarms-in-cloudwatch)** | CloudWatch alarm on actual charges. | Region |
| **[Budgets](../Account%20Billing%20and%20Support/Billing-and-Costing.md#2-budgets)** | Alerts when cost or usage exceeds (or is forecast to exceed) a budget. | Global |
| **[Cost Anomaly Detection](../Account%20Billing%20and%20Support/Billing-and-Costing.md#aws-cost-anomaly-detection)** | Detect unusual spend using machine learning. | Global |
| **[Service Quotas](../Account%20Billing%20and%20Support/Billing-and-Costing.md#aws-service-quotas)** | Notify you when you are close to a service quota. | Region |
| **[Trusted Advisor](../Account%20Billing%20and%20Support/Billing-and-Costing.md#aws-trusted-advisor)** | Recommendations on cost, performance, security and more. | Global |
| **[Basic Support](../Account%20Billing%20and%20Support/Support-Plans.md#aws-basic-support-plan)** | Free plan with customer service and core Trusted Advisor checks. | Pricing |
| **[Business Support+](../Account%20Billing%20and%20Support/Support-Plans.md#aws-business-support-plan-247)** | 24/7 support for production workloads. | Pricing |
| **[Enterprise Support](../Account%20Billing%20and%20Support/Support-Plans.md#aws-enterprise-support-plan-247)** | 24/7 support for business and mission-critical workloads, with a TAM. | Pricing |
| **[Unified Operations Support](../Account%20Billing%20and%20Support/Support-Plans.md#aws-unified-operations-support-plan-247)** | Highest level of support for the most critical workloads. | Pricing |

# [AWS Architecting and Ecosystem](../AWS%20Architecting%20and%20Ecosystem/AWS-Architecting.md)
| Service | What it does | Tags |
|---|---|---|
| **[Well-Architected Framework](../AWS%20Architecting%20and%20Ecosystem/AWS-Architecting.md#well-architected-framework)** | 6 pillars: Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability. | Concept |
| **[Well-Architected Tool](../AWS%20Architecting%20and%20Ecosystem/AWS-Architecting.md#aws-well-architected-tool)** | Free tool to review your architectures against the 6 pillars. | Tool |
| **[Customer Carbon Footprint Tool](../AWS%20Architecting%20and%20Ecosystem/AWS-Architecting.md#aws-customer-carbon-footprint-tool)** | Track, measure and forecast the carbon emissions from your AWS usage. | Tool |
| **[Cloud Adoption Framework (CAF)](../AWS%20Architecting%20and%20Ecosystem/AWS-CAF-and-Ecosystem.md#aws-cloud-adoption-framework-aws-caf)** | Plan for digital transformation, grouped in six perspectives. | Concept |
| **[Marketplace](../AWS%20Architecting%20and%20Ecosystem/AWS-CAF-and-Ecosystem.md#aws-marketplace)** | Digital catalog of 3rd party software, billed through your AWS bill. | Program |
| **[Partner Network (APN)](../AWS%20Architecting%20and%20Ecosystem/AWS-CAF-and-Ecosystem.md#aws-professional-services-and-partner-network)** | Technology, Consulting and Training Partners. | Program |
| **[re:Post](../AWS%20Architecting%20and%20Ecosystem/AWS-CAF-and-Ecosystem.md#aws-repost)** | AWS-managed Q&A service, the StackOverflow of AWS. | Program |
| **[re:Post Knowledge Center](../AWS%20Architecting%20and%20Ecosystem/AWS-CAF-and-Ecosystem.md#aws-repost-knowledge-center)** | The most frequent and common questions and requests. | Program |
| **[Managed Services (AMS)](../AWS%20Architecting%20and%20Ecosystem/AWS-CAF-and-Ecosystem.md#aws-managed-services-ams)** | AWS experts manage and operate your infrastructure. | Program |
