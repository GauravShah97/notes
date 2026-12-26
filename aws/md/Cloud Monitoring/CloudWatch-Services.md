# CloudWatch Metrics
- CloudWatch provides a few default metrics for every service in AWS.
- A metric is a variable to monitor (CPUUtilization, NetworkIn…).
- Metrics have timestamps.
- We can create our own custom CloudWatch dashboards of metrics.

## Important Metrics
- **EC2 instances**: CPU Utilization, Status Checks, Network (not RAM).
  - Default metrics every 5 minutes.
  - **Option for Detailed Monitoring ($$$)**: metrics every 1 minute.
- **EBS volumes**: Disk Read/Writes.
- **S3 buckets**: BucketSizeBytes, NumberOfObjects, AllRequests.
- **Billing**: Total Estimated Charge (only in us-east-1).
- **Service Limits**: how much you've been using a service API.
- **Custom metrics**: push your own metrics.

> Exam tip: EC2 memory (RAM) isn't a default metric, so push it as a **custom metric**. Billing data appears only in **us-east-1**.

# CloudWatch Alarms
CloudWatch Alarms are used to trigger notifications for any metric.
- We have various options to put alarms on e.g. CPU %, max, min, etc…
- You can choose the period over which to evaluate an alarm.
- **Example**: create a billing alarm on the CloudWatch Billing metric.
- **Alarm States**: OK, INSUFFICIENT_DATA, ALARM.

# CloudWatch Logs
CloudWatch Logs can collect logs from Elastic Beanstalk, ECS, AWS Lambda, CloudTrail (based on filter), CloudWatch log agents and Route 53.

Other points:
- CloudWatch enables real-time monitoring of logs.
- CloudWatch Logs retention is adjustable.
- By default, no logs from EC2 instances go to CloudWatch. We must run a CloudWatch agent on EC2 to push the log files into CloudWatch Logs.
- The CloudWatch log agent can be set up on-premises too.

> Exam tip: Send logs from EC2 or on-premises servers to CloudWatch → install the **CloudWatch agent**.

# CloudWatch Events (EventBridge)
We can set events in EventBridge in multiple ways:
1. **Schedule**: Cron jobs (scheduled scripts).
2. **Event Pattern**: Event rules to react to a service doing something.

Targets:
- Trigger Lambda functions, send SQS/SNS messages…

You can have EventBridge triggered through:
- The AWS services (Default Event Bus).
- AWS SaaS partners like Zendesk or Datadog (Partner Event Bus).
- Your custom apps (Custom Event Bus).

You can archive events (all/filter) sent to an event bus (indefinitely or set period). It gives us the ability to replay archived events.

> Exam tip: Run a scheduled job (cron), or react when an AWS service does something → **EventBridge**.

Next Page: [Other Monitoring Services](Other-Monitoring-Services.md)
