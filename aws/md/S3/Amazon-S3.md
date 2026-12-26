# Amazon S3
- Amazon S3 is one of the main building blocks of AWS. It's advertised as "infinitely scaling" storage.
- Amazon S3 allows people to store objects (files) in "buckets" (directories).
- Buckets are defined at the Region level.

## S3 Bucket Naming
- **Shared Global Namespace**: buckets have a globally unique name (across all Regions and all accounts).
- **Account Regional Namespace**: allows for "reuse" of the same bucket name across Regions.

### S3 Naming Constraints
- No uppercase, no underscore.
- Not an IP.
- Must start with a lowercase letter or number.
- Must NOT start with the prefix `xn--`.
- Must NOT end with the suffix `-s3alias`.

> Exam tip: Buckets live in one Region, but bucket names are unique across all AWS accounts. So S3 is a **Region** service with a **global namespace**.

# Amazon S3 Objects
- Objects (files) have a Key.
- The key is the FULL path and is composed of prefix + object name:
  - `s3://my-bucket/my_folder1/another_folder/my_file.txt`
- There's no concept of "directories" within buckets (although the UI will trick you into thinking otherwise).
- They are just keys with very long names that contain slashes ("/").
- Object values are the content of the body:
  - Max. object size is 50 TB. If uploading more than 5 GB, you must use "multi-part upload".

> Exam tip: Uploading a file larger than 5 GB → **multi-part upload**.

# Amazon S3 Use Cases
- Backup and storage
- Disaster Recovery
- Archive
- Hybrid Cloud storage
- Application hosting
- Media hosting
- Data lakes & big data analytics
- Software delivery
- Static website

Next Page: [S3 Security](S3-Security.md)
