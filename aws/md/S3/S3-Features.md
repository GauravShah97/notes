# Amazon S3: Static Website Hosting
- S3 can host static websites and have them accessible on the Internet.
- The website URL will be (depending on the Region):
  - `http://bucket-name.s3-website-aws-region.amazonaws.com`
  - `http://bucket-name.s3-website.aws-region.amazonaws.com`
- If you get a 403 Forbidden error, make sure the bucket policy allows public reads!

> Exam tip: The website returns **403 Forbidden** → the bucket policy doesn't allow public reads.

# Amazon S3: Versioning
- You can version your files in Amazon S3.
- It is enabled at the bucket level.
- Overwriting the same key changes the "version": 1, 2, 3, ...
- It is best practice to version your buckets:
  - Protect against unintended deletes (ability to restore a version).
  - Easy rollback to a previous version.
- **Notes**:
  - Any file that is not versioned prior to enabling versioning will have the version "null".
  - Suspending versioning does not delete the previous versions.

> Exam tip: Protect against accidental deletes, or roll back to an earlier file → enable **Versioning**.

# Amazon S3: Replication (CRR & SRR)
- Versioning must be enabled in both the source and destination buckets.
- **Cross-Region Replication (CRR)**: replicate to a bucket in a different Region.
- **Same-Region Replication (SRR)**: replicate to a bucket in the same Region.
- Buckets can be in different AWS accounts.
- Copying is asynchronous.
- You must give proper IAM permissions to S3.
- **Use cases**:
  - **CRR**: compliance, lower latency access, replication across accounts.
  - **SRR**: log aggregation, live replication between production and test.

> Exam tip: Copy objects to another Region for compliance or lower latency → **CRR**. Copy within the same Region, for log aggregation or production to test → **SRR**. Both need **Versioning** on both buckets.

# Hybrid Cloud for Storage
- Part of your infrastructure is on-premises, and part of it is on the cloud.
- This can be due to:
  - Long cloud migrations
  - Security requirements
  - Compliance requirements
  - IT strategy
- S3 is a proprietary storage technology (unlike EFS / NFS), so to expose the S3 data on-premises, we use AWS Storage Gateway!

# AWS Storage Gateway
- A bridge between on-premises data and cloud data in S3.
- A hybrid storage service that allows on-premises to seamlessly use the AWS Cloud.
- **Use cases**: disaster recovery, backup & restore, tiered storage.

> Exam tip: On-premises servers need to use S3 storage (hybrid cloud) → **Storage Gateway**.

Next Page: [S3 Storage Classes](S3-Storage-Classes.md)
