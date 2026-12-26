# AWS STS (Security Token Service)
- STS enables you to create temporary, limited-privileges credentials to access your AWS resources.
- **Short-term credentials**: you configure the expiration period.

## Use cases
- **Account Access**: IAM Roles for cross/same account access.
- **Identity federation**: manage user identities in external systems, and provide them with STS tokens to access AWS resources.
- **IAM Roles for Amazon EC2**: provide temporary credentials for EC2 instances to access AWS resources.

![AWS STS: a user assumes an IAM role, STS returns temporary credentials, and the user accesses AWS resources](../../diagrams/sts.svg)

> Exam tip: Temporary credentials for roles, cross-account access or federation → **STS**.

# Amazon Cognito
- Cognito is a way to provide identity for your web and mobile application users (potentially millions of users).
- Instead of creating them an IAM user, you create a user in Cognito.
- Cognito creates a database of users for your mobile & web applications.

![Amazon Cognito: mobile and web applications log in through Cognito, which keeps the user database and accepts social identity providers](../../diagrams/cognito.svg)

> Exam tip: Sign-up and sign-in for millions of web or mobile app users → **Cognito**, not IAM users.

# AWS IAM Identity Center
- One login (single sign-on) for all your:
  - AWS accounts in AWS Organizations.
  - Business cloud applications (e.g., Salesforce, Box, Microsoft 365, ...).
  - SAML 2.0-enabled applications.
  - EC2 Windows Instances.
- **Identity providers**:
  - Built-in identity store in IAM Identity Center.
  - Third-party: Active Directory (AD), OneLogin, Okta, ...

> Exam tip: One login for many AWS accounts and business apps → **IAM Identity Center**.

# AWS Directory Services
- AWS Directory Services integrate Microsoft Active Directory in AWS.

It comes in 3 types:

## AWS Managed Microsoft AD
- Create your own AD in AWS, manage users locally, supports MFA.
- Establish "trust" connections with your on-premises AD.

## AD Connector
- Directory Gateway (proxy) to redirect to on-premises AD, supports MFA.
- Users are managed on the on-premises AD.

## Simple AD
- AD-compatible managed directory on AWS.
- Cannot be joined with on-premises AD.

> Exam tip: Users stay in your on-premises AD and AWS just forwards requests → **AD Connector**. A full AD in AWS with a trust to on-premises → **AWS Managed Microsoft AD**. A standalone, simple AD in AWS → **Simple AD**.

## Microsoft Active Directory (AD)
- Microsoft AD is found on any Windows Server with AD Domain Services.
- It stores a database of objects: User Accounts, Computers, Printers, File Shares, Security Groups.
- Provides us with centralized security management: create accounts, assign permissions.

Next Page: [Account Management](../Account%20Billing%20and%20Support/Account-Management.md)
