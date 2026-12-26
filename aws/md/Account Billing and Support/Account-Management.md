# AWS Organizations
- AWS Organizations allows you to manage multiple AWS accounts.
- It is a global service.
- The main account is the master (management) account, and the other accounts are the child (member) accounts.
- An API is available to automate AWS account creation.
- Restrict account privileges using Service Control Policies (SCP).

## Organizational Units (OU)
- Accounts can be grouped into OUs, for example by business unit, by environment lifecycle, or by project.
- OUs can be nested, for example a Prod OU that contains a Finance OU and an HR OU.

![AWS Organization: a Root OU with the master account, a Dev OU, and a Prod OU that contains Finance and HR OUs](../../diagrams/org-structure.svg)

## Cost Benefits
- **Consolidated Billing across all accounts**: single payment method.
- Pricing benefits from aggregated usage (volume discount for EC2, S3, ...).
- Pooling of Reserved EC2 instances for optimal savings.

> Exam tip: Many accounts, one bill, shared volume discounts and shared Reserved Instances → **AWS Organizations** with **consolidated billing**.

# Multi Account Strategies
- Create accounts per department, per cost center, per dev / test / prod, based on regulatory restrictions (using SCP), for better resource isolation (e.g., VPC), to have separate per-account service limits, an isolated account for logging, etc.
- When using multiple accounts, we:
  - Can use tagging standards for billing purposes.
  - Should enable CloudTrail on all accounts and send the logs to a central S3 account.
  - Should send CloudWatch Logs to a central logging account.

# AWS Organizations Policies
## 1. Service Control Policies (SCP)
- An SCP is used to whitelist or blacklist IAM actions.
- It is applied at the OU or account level, and does not apply to the master (management) account.
- It is applied to all the users and roles of the account, including the root user.
- It does not affect service-linked roles:
  - Service-linked roles enable other AWS services to integrate with AWS Organizations and can't be restricted by SCPs.
- An SCP must have an explicit Allow (it does not allow anything by default).
- **Use cases**:
  - Restrict access to certain services in certain accounts (e.g., can't use EMR).
  - Enforce PCI compliance by explicitly disabling services.

### SCP Examples
- **Blacklist strategy**: keep the default policy that allows everything, and add Deny statements for the actions or services you want to block.
- **Whitelist strategy**: remove the allow-everything default, and explicitly Allow only the actions or services you want to permit.
- More examples are in the [AWS documentation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_example-scps.html).

> Exam tip: Restrict what accounts in an OU can do, even their root user → **SCP**. An SCP never grants permissions, and it doesn't apply to the management account.

# AWS Control Tower
- AWS Control Tower is an easy way to set up and govern a secure and compliant multi-account AWS environment based on best practices.
- **Benefits**:
  - Automate the set up of your environment in a few clicks.
  - Automate ongoing policy management using guardrails.
  - Detect policy violations and remediate them.
  - Monitor compliance through an interactive dashboard.
- AWS Control Tower runs on top of AWS Organizations:
  - It automatically sets up AWS Organizations to organize accounts and implements SCPs (Service Control Policies).

> Exam tip: Set up a secure multi-account environment with guardrails in a few clicks → **Control Tower**.

# AWS Resource Access Manager (AWS RAM)
- Share AWS resources that you own with other AWS accounts.
- Share with any account or within your Organization.
- Avoid resource duplication!
- Supported resources include Aurora, VPC Subnets, Transit Gateway, Route 53, EC2 Dedicated Hosts, License Manager Configurations, ...
- **Example**: the VPC owner shares a private subnet with other accounts, which can then launch their own resources (e.g., EC2, ALB) in it.

> Exam tip: Share resources like subnets or Transit Gateways with other accounts → **Resource Access Manager**.

# AWS Service Catalog
- Users that are new to AWS have too many options and may create stacks that are not compliant / in line with the rest of the organization. AWS Service Catalog gives them a fixed set of options instead.
- It is also a quick self-service portal to launch a set of authorized products pre-defined by admins.
- **Includes**: virtual machines, databases, storage options, etc.
- **Admin tasks**: create a Product (CloudFormation templates), group Products into a Portfolio (a collection of products), and set a Control (IAM permissions to access portfolios).
- **User tasks**: see the Product List (authorized by IAM) and launch products. Provisioned Products are ready to use, properly configured and properly tagged.

![AWS Service Catalog: admins create products, portfolios and controls, and users launch authorized products](../../diagrams/service-catalog.svg)

> Exam tip: Let users launch only pre-approved, pre-configured products → **Service Catalog**.

Next Page: [Pricing Models in AWS](AWS-Pricing-Models.md)
