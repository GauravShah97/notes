# Amazon Machine Image (AMI)
- An AMI is a customization of an EC2 instance. You add your own software, configuration, operating system, monitoring, etc. to your EC2 instance.
- It provides faster boot / configuration time because all your software is pre-packaged.
- AMIs are built for a specific Region (and can be copied across Regions).
- You can launch EC2 instances from:
  - **A Public AMI**: AWS provided.
  - **Your own AMI**: you make and maintain them yourself.
  - **An AWS Marketplace AMI**: an AMI someone else made (and potentially sells).

> Exam tip: AMIs are tied to a Region. To launch one in another Region, **copy the AMI** there first.

# AMI Process (from an EC2 instance)
1. Start an EC2 instance and customize it with your software and configuration.
2. Stop the instance. This is not required, but it is recommended so that the data stays consistent.
3. Build an AMI from the instance. This also creates EBS snapshots.
4. Copy the custom AMI to other Regions if you need it there.
5. Launch new instances from the AMI.

# EC2 Image Builder
- EC2 Image Builder is used to automate the creation of virtual machine images or container images.
- It automates the creation, maintenance, validation and testing of EC2 AMIs.
- It can be run on a schedule (weekly, whenever packages are updated, etc.).
- EC2 Image Builder is a free service, and you only pay for the underlying resources.

![EC2 Image Builder: a builder instance is customized and creates a new AMI, a test instance validates it, and the AMI is distributed to one or more Regions](../../diagrams/image-builder.svg)

Next Page: [EBS Volume](../EC2%20Instance%20Storage/EBS-Volume.md)
