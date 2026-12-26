# EBS Volume

- An EBS (Elastic Block Store) Volume is a network drive you can attach to your instances while they run.
- It allows your instances to persist data, even after their termination.
- It can only be mounted to one instance at a time (at the CCP level).
- It is bound to a specific Availability Zone.
- **Analogy**: think of it as a "network USB stick".

# EBS Volume Features
### 1. It's a network drive (i.e., not a physical drive)
- It uses the network to communicate with the instance, which means there might be a bit of latency.
- It can be detached from an EC2 instance and attached to another one quickly.

### 2. It's locked to an Availability Zone (AZ)
- An EBS Volume in us-east-1a cannot be attached to us-east-1b.
- To move a volume across, you first need to snapshot it.

> Exam tip: Move an EBS volume to another AZ → **snapshot** it, then create a new volume from the snapshot in the target AZ.

### 3. It has a provisioned capacity (size in GBs, and IOPS)
- You get billed for all the provisioned capacity.
- You can increase the capacity of the drive over time.

![EBS volume example: volumes attached to EC2 instances in us-east-1a and us-east-1b, plus one unattached volume](../../diagrams/ebs-example.svg)

## EBS Delete on Termination Attribute
- The Delete on Termination attribute controls the EBS behavior when an EC2 instance terminates:
  - By default, the root EBS volume is deleted (attribute enabled).
  - By default, any other attached EBS volume is not deleted (attribute disabled).
- This can be controlled by the AWS console / AWS CLI.
- **Use case**: preserve the root volume when the instance is terminated.

> Exam tip: Keep the root volume after its instance is terminated → turn **Delete on Termination** off for that volume.

# EBS Snapshots
- Snapshots are used to make a backup (snapshot) of your EBS volume at a point in time.
- It is not necessary to detach the volume to take a snapshot, but it is recommended.
- You can copy snapshots across AZ or Region.

## EBS Snapshots Features
### EBS Snapshot Archive
- Move a snapshot to an "archive tier" that is ~75% cheaper.
- Restoring from the archive takes within 24 to 72 hours.

### Recycle Bin for EBS Snapshots
- Set up rules to retain deleted snapshots so you can recover them after an accidental deletion.
- Specify retention (from 1 day to 1 year).

# EC2 Instance Store
- EBS volumes are network drives with good but "limited" performance.
- If you need a high-performance hardware disk, use EC2 Instance Store.
  - Better I/O performance.
- EC2 Instance Store loses its storage if the instance is stopped (ephemeral).
- It is good for buffer / cache / scratch data / temporary content.
- Risk of data loss if the hardware fails.
- Backups and replication are your responsibility.

> Exam tip: Highest disk performance for temporary data (buffer, cache, scratch) → **Instance Store**. Data that must survive a stop → **EBS**.

Next Page: [EFS and FSx](EFS-and-FSx.md)
