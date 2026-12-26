# CloudFormation
- CloudFormation is a declarative way of outlining your AWS Infrastructure, for any resources.
- CloudFormation creates the resources, in the right order, with the exact specified configuration.
- Infrastructure as Code, works with almost all AWS resources.
- Repeat across Regions & Accounts.

## Advantages of CloudFormation
### Infrastructure as Code
- No resources are manually created, which is excellent for control.
- Changes to the infrastructure are reviewed through code.

### Cost
- Each resource within the stack is tagged with an identifier so you can easily see how much a stack costs you.
- **Savings strategy**: In Dev, you could automate deletion of templates at 5 PM and recreate them at 8 AM, safely.

### Productivity
- Ability to destroy and re-create an infrastructure on the cloud on the fly.
- Automated generation of a diagram for your templates through **Infrastructure Composer**.

# AWS CDK
- Define your cloud infrastructure using a programming language.
- The code is "compiled" into a CloudFormation template (JSON/YAML).
- You can therefore deploy infrastructure and application runtime code together. Great for Lambda functions OR Docker containers in ECS / EKS.

> Exam tip: Infrastructure as code in JSON or YAML templates → **CloudFormation**. Infrastructure written in a programming language, compiled to CloudFormation → **CDK**.

# AWS Infrastructure Composer
- Visually design and build serverless applications quickly on AWS.
- Deploy AWS infrastructure code without needing to be an expert in AWS.
- Configure how your resources interact with each other.
- Generates Infrastructure as Code (IaC) using CloudFormation.
- Ability to import existing CloudFormation / SAM (Serverless Application Model) templates to visualize them.

# Systems Manager (SSM) (hybrid)
- AWS Systems Manager helps manage a fleet of EC2 instances and on-premises systems at scale, hence a hybrid service.
- SSM helps get operational insights about the state of your infrastructure.
- To use SSM, we need to install the SSM agent onto the systems we control (EC2 or on-premises).

## Most Important Features of SSM
- Patching automation for enhanced compliance.
- Run commands or configurations across an entire fleet of servers.
- Store parameter configuration with the SSM Parameter Store.

> Exam tip: Patch, or run commands across, a fleet of EC2 and on-premises servers → **Systems Manager** (needs the SSM agent installed).

# Systems Manager: SSM Session Manager
SSM Session Manager allows you to start a secure shell on your EC2 and on-premises servers.

## Benefits of SSM Session Manager
- No SSH access, bastion hosts, or SSH keys needed.
- No port 22 needed (better security).
- Supports Linux, macOS, and Windows.
- Send session log data to S3 or CloudWatch Logs.

> Exam tip: A secure shell on instances with no SSH keys, no port 22 and no bastion host → **SSM Session Manager**.

# Systems Manager Parameter Store
- Secure storage for configuration and secrets.
- API Keys, passwords, configurations…
- Serverless, scalable, durable, easy SDK.
- Control access permissions using IAM.
- Version tracking & encryption (optional).

> Exam tip: Store configuration and secrets → **Parameter Store**. Secrets that rotate automatically → **Secrets Manager**.

Next Page: [Developer Services](Developer-Services.md)
