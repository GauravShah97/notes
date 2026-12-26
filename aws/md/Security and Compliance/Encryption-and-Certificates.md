# AWS Key Management Service (KMS)
- KMS manages the encryption keys for us.

## Encryption opt-in
- **EBS volumes**: encrypt volumes.
- **S3 buckets**: server-side encryption of objects (SSE-S3 enabled by default, SSE-KMS opt in).
- **Redshift database, RDS database, EFS drives**: encryption of data.

## Encryption automatically enabled
- CloudTrail Logs, S3 Glacier, Storage Gateway.

## Types of KMS Keys

### Customer Managed Key
- Created, managed and used by the customer, can be enabled or disabled.
- Possibility of a rotation policy (a new key is generated every year, the old key is preserved).
- Possibility to bring your own key.

### AWS Managed Key
- Created, managed and used on the customer's behalf by AWS.
- Used by AWS services (aws/s3, aws/ebs, aws/redshift).

### AWS Owned Key
- A collection of CMKs (customer master keys) that an AWS service owns and manages to use in multiple accounts.
- AWS can use those to protect resources in your account (but you can't view the keys).

# AWS CloudHSM
- AWS provisions dedicated hardware (HSM = Hardware Security Module) for encryption.
- You manage your own encryption keys entirely (not AWS).
- The HSM device is tamper resistant, FIPS 140-2 Level 3 compliant.

## CloudHSM Keys (custom keystore)
- Keys are generated from your own CloudHSM hardware device.
- Cryptographic operations are performed within the CloudHSM cluster.

> Exam tip: AWS manages the encryption keys → **KMS**. Dedicated hardware where only you manage the keys → **CloudHSM**.

# AWS Certificate Manager (ACM)
- ACM lets you easily provision, manage and deploy SSL/TLS certificates.
- Used to provide in-flight encryption for websites (HTTPS).
- Supports both public and private TLS certificates.
- Free of charge for public TLS certificates.
- Automatic TLS certificate renewal.
- **Integrations** (load TLS certificates on):
  - Elastic Load Balancers.
  - CloudFront Distributions.
  - APIs on API Gateway.

![Certificate Manager provisions TLS certificates on the load balancer: HTTPS from the user, HTTP to the instances](../../diagrams/acm-https-flow.svg)

> Exam tip: Free public SSL/TLS certificates with automatic renewal, for load balancers, CloudFront or API Gateway → **ACM**.

# AWS Secrets Manager
- AWS Secrets Manager is meant for storing secrets.
- Capability to force rotation of secrets every X days.
- Automates generation of secrets on rotation (uses Lambda).
- Integration with Amazon RDS (MySQL, PostgreSQL, Aurora).
- Secrets are encrypted using KMS.
- Mostly meant for RDS integration.

> Exam tip: Store database credentials with automatic rotation, especially for RDS → **Secrets Manager**.

Next Page: [Other Security Services](Other-Security-Services.md)
