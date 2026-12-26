# S3 Durability and Availability
## Durability
- High durability (99.999999999%, 11 9's) of objects across multiple AZs.
- Same for all storage classes.
- **Meaning**: if you store 10,000,000 objects with Amazon S3, you can on average expect to incur a loss of a single object once every 10,000 years.

## Availability
- Measures how readily available a service is.
- Varies depending on the storage class.
- **Example**: S3 Standard has 99.99% availability, which means it is not available for about 53 minutes a year.

> Exam tip: Durability (11 9's) is the **same for every storage class**. Availability is what differs.

# S3 Storage Classes

- S3 provides us a few storage options to choose from.
- We can move objects between classes manually or by using S3 Lifecycle Configurations.

# S3 Standard: General Purpose
- 99.99% availability.
- Used for frequently accessed data.
- Low latency and high throughput.
- Sustains 2 concurrent facility failures.
- **Use cases**: Big Data analytics, mobile & gaming applications, content distribution, ...

# S3 Infrequent Access
- For data that is less frequently accessed, but requires rapid access when needed.
- Lower cost than S3 Standard.

## Amazon S3 Standard-Infrequent Access (S3 Standard-IA)
- 99.9% availability.
- **Use cases**: Disaster Recovery, backups.

## Amazon S3 One Zone-Infrequent Access (S3 One Zone-IA)
- High durability (99.999999999%) in a single AZ. Data is lost when the AZ is destroyed.
- 99.5% availability.
- **Use cases**: storing secondary backup copies of on-premises data, or data you can recreate.

# Amazon S3 Glacier Storage Classes
- Low-cost object storage meant for archiving / backup.
- **Pricing**: price for storage + object retrieval cost.

## Amazon S3 Glacier Instant Retrieval
- Millisecond retrieval, great for data accessed once a quarter.
- Minimum storage duration of 90 days.

## Amazon S3 Glacier Flexible Retrieval (formerly Amazon S3 Glacier)
- **Retrieval times**: Expedited (1 to 5 minutes), Standard (3 to 5 hours), Bulk (5 to 12 hours, free).
- Minimum storage duration of 90 days.

## Amazon S3 Glacier Deep Archive
- For long-term storage.
- **Retrieval times**: Standard (12 hours), Bulk (48 hours).
- Minimum storage duration of 180 days.

# S3 Intelligent-Tiering
- Small monthly monitoring and auto-tiering fee.
- Moves objects automatically between access tiers based on usage.
- There are no retrieval charges in S3 Intelligent-Tiering.
- **Frequent Access tier (automatic)**: default tier.
- **Infrequent Access tier (automatic)**: objects not accessed for 30 days.
- **Archive Instant Access tier (automatic)**: objects not accessed for 90 days.
- **Archive Access tier (optional)**: configurable from 90 days to 700+ days.
- **Deep Archive Access tier (optional)**: configurable from 180 days to 700+ days.

# S3 Express One Zone
- High-performance, single Availability Zone storage class.
- Objects are stored in a Directory Bucket (a bucket in a single AZ).
- Handles 100,000s of requests per second with single-digit millisecond latency.
- Up to 10x better performance than S3 Standard (~50% lower costs).
- High durability (99.999999999%) and availability (99.95%).
- Co-locate your storage and compute resources in the same AZ (reduces latency).
- **Use cases**: latency-sensitive apps, data-intensive apps, AI & ML training, financial modeling, media processing, HPC, ...
- **Best integrated with**: SageMaker Model Training, Athena, EMR, Glue, ...

> Exam tip: Frequently accessed → **Standard**. Rarely accessed but needed fast → **Standard-IA**. Data you can recreate → **One Zone-IA**. Archive read about once a quarter, needed in milliseconds → **Glacier Instant Retrieval**. Archive you can wait minutes to hours for → **Glacier Flexible Retrieval**. Cheapest long-term archive, 12 to 48 hours to get it back → **Glacier Deep Archive**. Access pattern unknown or changing → **Intelligent-Tiering**.

Next Page: [Databases](../Databases/Databases.md)
