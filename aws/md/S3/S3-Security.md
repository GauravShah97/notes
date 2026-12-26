# Amazon S3 Security
- Amazon S3 has 2 types of security: user-based and resource-based.

## User-Based
- **IAM Policies**: define which API calls should be allowed for a specific user, group or role from IAM.

## Resource-Based
- **Bucket Policies**: bucket-wide rules, set from the S3 console. They allow cross-account access.
  - They are JSON-based policies, made of the Resources (buckets and objects), the Effect (Allow / Deny), the Actions (the set of APIs to allow or deny) and the Principal (the account or user the policy applies to).
  - Use a bucket policy to grant public access to the bucket, to force objects to be encrypted at upload, or to grant access to another account (cross-account).
- **Object Access Control List (ACL)**: finer grain (can be disabled).
- **Bucket Access Control List (ACL)**: less common (can be disabled).

## How access is decided
- An IAM principal can access an S3 object if the user's IAM permissions ALLOW it OR the resource policy ALLOWS it, AND there's no explicit DENY.

> Exam tip: Give another AWS account, or the public, access to a bucket → **bucket policy**. Give an IAM user or role in your own account access → **IAM policy**. An explicit **Deny** always wins.

## Block Public Access
- These bucket settings were created to prevent company data leaks.
- If you know your bucket should never be public, leave them on.
- They can be set at the account level.

# S3 Encryption
- **Encryption**: encrypt objects in Amazon S3 using encryption keys.
- **Server-Side Encryption (default)**: by default, everything in S3 is encrypted on the server side. The user uploads the file and the server encrypts it after receiving it.
- **Client-Side Encryption**: you can also choose to encrypt the file yourself before uploading it. This provides extra security for your data.

![S3 encryption: with server-side encryption (default) S3 encrypts the file after receiving it, with client-side encryption the user encrypts it before uploading](../../diagrams/s3-encryption.svg)

# IAM Access Analyzer for S3
- Ensures that only intended people have access to your S3 buckets.
- Evaluates S3 Bucket Policies, S3 ACLs and S3 Access Point Policies.
- Powered by IAM Access Analyzer.
- **Example**: a publicly accessible bucket, a bucket shared with another AWS account, ...

Next Page: [S3 Features](S3-Features.md)
