# Accessing AWS
- To access AWS, you have three options:
  - **AWS Management Console**: protected by password + MFA.
  - **AWS Command Line Interface (CLI)**: protected by access keys.
  - **AWS Software Development Kit (SDK)**: for code, protected by access keys.
- Access keys are generated through the AWS Console.
- Users manage their own access keys.
- Access Key ID ~= username.
- Secret Access Key ~= password.

# AWS CLI
- AWS CLI is an alternative to using the AWS Management Console that enables you to interact with AWS services using commands in your command-line shell.
- It provides direct access to the public APIs of AWS services.
- You can develop scripts to manage your resources.

# AWS Software Development Kit (AWS SDK)
- AWS SDK provides us language-specific APIs (set of libraries) that enable you to access and manage AWS services programmatically.
- It is embedded within your application.
- **Supports**: SDKs (JavaScript, Python, etc.), Mobile SDKs (Android, iOS, ...), IoT Device SDKs (Embedded C, Arduino, ...).
- **Example**: AWS CLI is built on the AWS SDK for Python.

# AWS CloudShell
- AWS CloudShell is a browser-based terminal in the AWS Management Console with the AWS CLI preinstalled.
- It uses the credentials of the signed-in user.
- Files are kept between sessions.

Next Page: [Amazon Elastic Compute Cloud](../Elastic%20Compute%20Cloud/Amazon-EC2.md)
