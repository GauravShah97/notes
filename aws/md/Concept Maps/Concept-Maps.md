# Learning course: the 19 chapters
![The 19 chapters in learning order, grouped into seven parts: Foundations, Compute, Storage and Databases, Networking and Global Reach, Building and Running Apps, Security, and Cost and Architecture.](../../diagrams/chapter-map.svg)

# [Cloud Computing: deployment models](../Cloud%20Computing/Cloud-Computing.md)
![Private cloud runs only in your own data center, public cloud runs only at a cloud provider, and hybrid cloud keeps sensitive assets on premises and extends other capacity to the public cloud.](../../diagrams/cloud-deployment-models.svg)

# [IAM: how a request is checked](../IAM/Identity-and-Access-Management.md)
![A user, code or an AWS service signs in with a password and MFA, access keys or an IAM role. IAM policies then allow or deny the request before it reaches the AWS resources. The root user has full access and should not be used.](../../diagrams/iam-request-flow.svg)

# [EC2: purchasing options](../Elastic%20Compute%20Cloud/EC2-Purchasing-Options.md)
![Which EC2 purchasing option fits which need: On-Demand for short unpredictable usage, Reserved Instances or Savings Plans for steady usage, Spot for interruptible work, Dedicated Hosts for licensing or compliance, Dedicated Instances for dedicated hardware, and Capacity Reservations for guaranteed capacity in one AZ.](../../diagrams/ec2-purchasing-options.svg)

# [EC2 Instance Storage: storage options](../EC2%20Instance%20Storage/EBS-Volume.md)
![An EC2 instance uses the Instance Store on its own host (fast, lost on stop), or reaches an EBS volume (one AZ), an EFS shared file system (many instances, across AZs) or an FSx file system over the network.](../../diagrams/ec2-storage-options.svg)

# [ELB and ASG: load balancer types](../ELB%20and%20ASG/ELB-and-ASG.md)
![The four AWS load balancers by network layer: Application at layer 7, Network at layer 4, Gateway at layer 3, and the retired Classic.](../../diagrams/elb-types.svg)

# [Other Compute Options: which service runs what](../Other%20Compute%20Options/Containers-Batch-and-Lightsail.md)
![Which AWS service runs which kind of code: containers are stored in ECR and run on ECS, Fargate or EKS, a short function runs in Lambda behind API Gateway, long batch jobs go to AWS Batch, and a simple website fits Lightsail.](../../diagrams/other-compute-options.svg)

# [S3: storage classes](../S3/S3-Storage-Classes.md)
![S3 storage classes from frequently accessed to deep archive: Standard, Standard-IA, One Zone-IA, Glacier Instant Retrieval, Glacier Flexible Retrieval and Glacier Deep Archive, plus Intelligent-Tiering and Express One Zone.](../../diagrams/s3-storage-classes.svg)

# [Databases: services by purpose](../Databases/Databases.md)
![AWS database services grouped by purpose: relational, NoSQL, caching, other special-purpose databases, and analytics.](../../diagrams/database-services.svg)

# [VPC and Networking: connectivity options](../VPC%20and%20Networking/Networking-Basics.md)
![A VPC connects to the internet through an Internet Gateway or NAT Gateway, to AWS services through gateway and interface endpoints, to other VPCs through VPC Peering or a Transit Gateway, and to on-premises networks and remote users through Site-to-Site VPN, Direct Connect or Client VPN.](../../diagrams/vpc-connectivity.svg)

# [Global Infrastructure: Regions, AZs and edge](../Global%20Infrastructure/AWS-Global-Infrastructure.md)
![An AWS Region holds several Availability Zones, each made of data centers. Edge Locations, Local Zones, Wavelength Zones and Outposts extend AWS closer to users and connect back to the Region.](../../diagrams/global-infrastructure.svg)

# [Cloud Integration: how applications talk](../Cloud%20Integration/Cloud-Integrations.md)
![How applications talk to each other: a direct call, an SQS queue, an SNS topic, a Kinesis stream with Data Firehose, Amazon MQ for RabbitMQ or ActiveMQ apps, and Step Functions for workflows.](../../diagrams/cloud-integration-patterns.svg)

# [Cloud Monitoring: who watches what](../Cloud%20Monitoring/Cloud-Monitoring.md)
![Monitoring in AWS: CloudWatch collects metrics, logs and events, alarms and EventBridge targets react to them, while CloudTrail, X-Ray and the Health Dashboard answer who did it, where the bottleneck is and whether AWS has a problem.](../../diagrams/cloud-monitoring-overview.svg)

# [Machine Learning: services by data type](../Machine%20Learning/Machine-Learning.md)
![AWS machine learning services by the kind of data: Rekognition for images and video, Textract and Kendra for documents, Comprehend and Translate for text, Transcribe, Polly, Lex and Connect for speech and voice, Personalize for recommendations, and SageMaker AI to build your own models.](../../diagrams/machine-learning-services.svg)

# [Other Services: by what you want to do](../Other%20Services/Other-Services.md)
![AWS services in this chapter by what you want to do: WorkSpaces and AppStream 2.0 for desktops and apps, IoT Core and Ground Station to connect things, Amplify, AppSync and Device Farm to build and test apps, and Pinpoint for customer messaging.](../../diagrams/other-services-overview.svg)

# [Security and Compliance: protection by layer](../Security%20and%20Compliance/DDoS-Protection-and-Firewalls.md)
![What protects each layer: IAM, SCPs, CloudTrail and GuardDuty protect the account, Network Firewall, VPC Endpoints and Flow Logs protect the VPC, a Network ACL and route table protect the subnet, and a Security Group, IAM role, Inspector and EBS encryption protect the EC2 instance.](../../diagrams/security-layers.svg)

# [Account, Billing and Support: support plans](../Account%20Billing%20and%20Support/Support-Plans.md)
![AWS Support plans as steps: Basic is free, Business Support+ is for production workloads, Enterprise for business-critical workloads and Unified Operations for mission-critical workloads, each adding to the plan before it.](../../diagrams/support-plans.svg)

# [AWS Architecting: the six pillars](../AWS%20Architecting%20and%20Ecosystem/AWS-Architecting.md)
![The Well-Architected Framework as six pillars (Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability) standing on AWS cloud best practices.](../../diagrams/well-architected-pillars.svg)

Next Page: [All Amazon Services](../All%20Amazon%20Services/All-Amazon-Services.md)
