# Identity and Access Management
- IAM is a global service.
- When you create an account in AWS, a root account is created by default. The root account shouldn't be used or shared.

## IAM components
1. **Users**: people within your organization, and they can be grouped.
2. **Groups**: only contain users, not other groups.

- Users don't have to belong to a group, and a user can belong to multiple groups.

![IAM users and groups: Developers, Operations and Audit Team groups, with Charles and David in two groups and Fred in none](../../diagrams/iam-users-groups.svg)

# IAM Permissions

- Users or Groups can be assigned JSON documents called policies.
- These policies define the permissions of the users.
- In AWS you apply the least privilege principle: don't give more permissions than a user needs.

# IAM Password Policy
- A strong password gives your account higher security.
- In AWS, you can set up a password policy:
  - Set a minimum password length.
  - Require specific character types: uppercase letters, lowercase letters, numbers, non-alphanumeric characters.
  - Allow all IAM users to change their own passwords.
  - Require users to change their password after some time (password expiration).
  - Prevent password re-use.

# Multi-Factor Authentication (MFA)
- Users have access to your account and can possibly change configurations or delete resources in your AWS account.
- MFA helps you to protect your root account and IAM users.
- MFA = password you know + security device you own.
- **Main benefit of MFA**: if a password is stolen or hacked, the account is not compromised.

## MFA device options in AWS
### Virtual MFA device
- Google Authenticator (phone only).
- Authy (phone only).

### Universal 2nd Factor (U2F) Security Key
- YubiKey by Yubico (third party): supports multiple root and IAM users using a single security key.

### Hardware Key Fob MFA Device
- Provided by Gemalto (third party).

### Hardware Key Fob MFA Device for AWS GovCloud (US)
- Provided by SurePassID (third party).

> Exam tip: The first thing to do with a new account → enable **MFA on the root user**.

# IAM Roles for Services
- IAM roles allow AWS services to perform actions on your behalf. To do so, we assign permissions to AWS services with IAM roles.
- **Common roles**: EC2 Instance Roles, Lambda Function Roles, Roles for CloudFormation.
- **Trusted entity (trust policy)**: states which principal can assume the role. Choosing the EC2 service makes it a role for EC2 instances.

> Exam tip: An AWS service (like an EC2 instance) needs to call another service → give it an **IAM role**, never access keys stored on the instance.

# IAM Policy Structure
![IAM policy structure: a JSON policy with Version, Id and Statement, and the fields inside a statement](../../diagrams/iam-policy-structure.svg)

# Root user privileges
- Root user = Account Owner (created when the account is created).
- Has complete access to all AWS services and resources.
- **Actions that can be performed only by the root user**:
  - Change account settings.
  - Close your AWS account.
  - Change or cancel your AWS Support plan.
  - Register as a seller in the Reserved Instance Marketplace.

# IAM Security Tools
## IAM Credentials Report (account-level)
- IAM Credentials Report generates a report that lists all your account's users and the status of their various credentials.

## IAM Access Advisor (user-level)
- Access Advisor shows the service permissions granted to a user and when those services were last accessed.
- You can use this information to revise your policies.

> Exam tip: List of all users and their credential status → **Credentials Report** (account-level). Which services a user actually used, and when → **Access Advisor** (user-level).

# IAM Guidelines & Best Practices
- Don't use the root account except for AWS account setup.
- One physical user = One AWS user.
- Assign users to groups and assign permissions to groups.
- Create a strong password policy.
- Use and enforce the use of Multi-Factor Authentication (MFA).
- Create and use roles for giving permissions to AWS services.
- Use access keys for programmatic access (CLI / SDK).
- Audit permissions of your account using IAM Credentials Report & IAM Access Advisor.
- Never share IAM users & access keys.

> Exam tip: Give permissions to **groups**, not individual users, and follow **least privilege**.

Next Page: [Accessing AWS](Accessing-AWS.md)
