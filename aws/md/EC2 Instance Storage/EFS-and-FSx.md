# EFS (Elastic File System)
- EFS is a managed NFS (Network File System) that can be mounted on 100s of EC2 instances.
- EFS works with Linux EC2 instances in multi-AZ.
- Highly available, scalable, expensive (3x gp2), pay per use, no capacity planning.

# EBS vs EFS
- EBS is AZ specific. If you need the data in another AZ, you must snapshot the volume and restore a copy there.
- EFS is a shared drive: it can be mounted from multiple AZs at the same time, so no copy is needed.

![EBS compared with EFS: an EBS volume is restored from a snapshot into another AZ, while EFS is shared through a mount target in each AZ](../../diagrams/ebs-vs-efs.svg)

# EFS Infrequent Access (EFS-IA)
- A storage class that is cost-optimized for files not accessed every day.
- Up to ~92% lower cost compared to EFS Standard.
- EFS automatically moves your files to EFS-IA based on the last time they were accessed.
- Enable EFS-IA with a Lifecycle Policy.
- **Example**: move files that are not accessed for 60 days to EFS-IA.
- Transparent to the applications accessing EFS.

![EFS Lifecycle Policy: a file with no access for 60 days moves from EFS Standard to EFS IA](../../diagrams/efs-ia.svg)

> Exam tip: Cut the cost of rarely used files on EFS → **EFS-IA**, turned on with a lifecycle policy.

# Amazon FSx
- Amazon FSx is a fully managed service used to launch third-party high-performance file systems on AWS.
- It comes in multiple flavors, but 2 main examples:
  - FSx for Windows File Server
  - FSx for Lustre

# Amazon FSx for Windows File Server
- A fully managed, highly reliable and scalable Windows native shared file system.
- Built on Windows File Server.
- Supports the SMB (Server Message Block) protocol & Windows NTFS (New Technology File System).
- Integrated with Microsoft Active Directory.
- Can be accessed from AWS or your on-premises infrastructure.

![FSx for Windows File Server: an EC2 instance and a Windows client in a corporate data center access the same share over SMB](../../diagrams/fsx-windows.svg)

# Amazon FSx for Lustre
- A fully managed, high-performance, scalable file storage for High Performance Computing (HPC).
- The name Lustre is derived from "Linux" and "cluster".
- **Use cases**: Machine Learning, Analytics, Video Processing, Financial Modeling, ...
- Scales up to 100s of GB/s, millions of IOPS, sub-ms latencies.

![FSx for Lustre: linked to Amazon S3 and accessed by compute instances and a corporate server](../../diagrams/fsx-lustre.svg)

> Exam tip: One instance in one AZ → **EBS**. Many Linux instances across AZs sharing files → **EFS**. Windows shared drive (SMB, Active Directory) → **FSx for Windows File Server**. HPC or machine learning at very high speed → **FSx for Lustre**.

Next Page: [Scalability and Elasticity](../ELB%20and%20ASG/Scalability-and-Elasticity.md)
