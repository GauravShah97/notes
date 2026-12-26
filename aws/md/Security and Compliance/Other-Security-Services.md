# Amazon GuardDuty
- Intelligent threat discovery to protect your AWS account.
- Uses Machine Learning algorithms, anomaly detection, and 3rd party data.
- One click to enable (30 days trial), no need to install software.
- **Input data** includes:
  - **CloudTrail Events Logs**: unusual API calls, unauthorized deployments.
  - **CloudTrail Management Events**: create VPC subnet, create trail, etc.
  - **CloudTrail S3 Data Events**: get object, list objects, delete object, etc.
  - **VPC Flow Logs**: unusual internal traffic, unusual IP address.
  - **DNS Logs**: compromised EC2 instances sending encoded data within DNS queries.
  - **Optional Features**: EKS Audit Logs, RDS and Aurora, EBS, Lambda, S3 Data Events, etc.
- Can set up EventBridge rules to be notified of findings.
- EventBridge rules can target AWS Lambda or SNS.
- Can protect against cryptocurrency attacks (has a dedicated "finding" for it).

> Exam tip: Detect threats like crypto-mining or unusual API calls, using CloudTrail, VPC Flow Logs and DNS logs → **GuardDuty**.

# Amazon Inspector
- Automated security assessments.

## For EC2 instances
- Leverages the AWS Systems Manager (SSM) agent.
- Analyzes against unintended network accessibility.
- Analyzes the running OS against known vulnerabilities.

## For container images pushed to Amazon ECR
- Assessment of container images as they are pushed.

## For Lambda functions
- Identifies software vulnerabilities in function code and package dependencies.
- Assessment of functions as they are deployed.

## Reporting
- Reporting and integration with AWS Security Hub.
- Sends findings to Amazon EventBridge.

> Exam tip: Scan EC2 instances, container images in ECR, or Lambda functions for software vulnerabilities → **Inspector**.

# AWS Config
- Helps with auditing and recording compliance of your AWS resources.
- Helps record configurations and changes over time.
- Possibility of storing the configuration data in S3 (analyzed by Athena).
- **Questions that can be solved by AWS Config**:
  - Is there unrestricted SSH access to my security groups?
  - Do my buckets have any public access?
  - How has my ALB configuration changed over time?
- You can receive alerts (SNS notifications) for any changes.
- AWS Config is a per-region service.
- Can be aggregated across regions and accounts.

## AWS Config Resource
- View compliance of a resource over time.
- View configuration of a resource over time.
- View CloudTrail API calls if enabled.

> Exam tip: Track configuration changes and compliance over time, such as "is SSH open to the world?" → **Config**.

# Amazon Macie
- Amazon Macie is a fully managed data security and data privacy service that uses machine learning and pattern matching to discover and protect your sensitive data in AWS.
- Macie helps identify and alert you to sensitive data, such as personally identifiable information (PII).

> Exam tip: Find personal data (PII) in **S3** buckets → **Macie**.

# AWS Security Hub
- Central security tool to manage security across several AWS accounts and automate security checks.
- Integrated dashboards showing current security and compliance status to quickly take actions.
- Automatically aggregates alerts in predefined or personal findings formats from various AWS services and AWS partner tools:
  - Config.
  - GuardDuty.
  - Inspector.
  - Macie.
  - IAM Access Analyzer.
  - AWS Systems Manager.
  - AWS Firewall Manager.
  - AWS Health.
  - AWS Partner Network Solutions.
- Must first enable the AWS Config service.

# Amazon Detective
- Amazon Detective analyzes, investigates, and quickly identifies the root cause of security issues or suspicious activities (using ML and graphs).
- Automatically collects and processes events from VPC Flow Logs, CloudTrail, and GuardDuty, and creates a unified view.
- Produces visualizations with details and context to get to the root cause.

> Exam tip: One dashboard of security findings across accounts → **Security Hub**. Investigate the root cause of a finding → **Detective**.

# AWS Abuse
- Report suspected AWS resources used for abusive or illegal purposes.
- **Abusive and prohibited behaviors**: spam, port scanning, DoS or DDoS attacks, intrusion attempts, hosting objectionable or copyrighted content, distributing malware.

# AWS Artifact (not really a service)
- A portal that provides customers with on-demand access to AWS compliance documentation and AWS agreements.
- **Artifact Reports**: allows you to download AWS security and compliance documents from third-party auditors, like AWS ISO certifications, Payment Card Industry (PCI), and System and Organization Control (SOC) reports.
- **Artifact Agreements**: allows you to review, accept, and track the status of AWS agreements such as the Business Associate Addendum (BAA) or the Health Insurance Portability and Accountability Act (HIPAA) for an individual account or in your organization.
- Can be used to support internal audit or compliance.

> Exam tip: Download compliance reports (ISO, PCI, SOC) or accept agreements like the BAA → **Artifact**.

# IAM Access Analyzer
- IAM Access Analyzer helps you find out which resources are shared externally:
  - S3 buckets.
  - IAM roles.
  - KMS keys.
  - Lambda functions and layers.
  - SQS queues.
  - Secrets Manager secrets.
- **Zone of trust**: an AWS account or an AWS Organization.
- Access outside the zone of trust => findings.

![Access Analyzer: access from outside the zone of trust is reported as a finding](../../diagrams/access-analyzer-zone-of-trust.svg)

> Exam tip: Find resources shared outside your account or Organization → **IAM Access Analyzer**.

Next Page: [Advanced Identity Services](../Advanced%20Identity/Advanced-Identity-Services.md)
