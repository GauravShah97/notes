# AWS CloudTrail
- CloudTrail provides governance, compliance and audit for your AWS Account. It is enabled by default.
- CloudTrail helps us get a history of events / API calls made within your AWS Account by:
  - Console.
  - SDK.
  - CLI.
  - AWS Services.
- Can put logs from CloudTrail into CloudWatch Logs or S3.
- A trail can be applied to All Regions (default) or a single Region.
- If a resource is deleted in AWS, investigate CloudTrail first!

> Exam tip: Who made an API call, or who deleted a resource → **CloudTrail**. Performance metrics → **CloudWatch**.

# CloudTrail Insights
- CloudTrail Insights automates the analysis of your CloudTrail Events.

# AWS X-Ray
- AWS X-Ray helps us with visual analysis of our applications.

## Advantages
- Troubleshooting performance (bottlenecks).
- Understand dependencies in a microservice architecture.
- Pinpoint service issues.
- Review request behavior.
- Find errors and exceptions.
- Are we meeting time SLA?
- Where am I throttled?
- Identify users that are impacted.

> Exam tip: Trace requests through microservices to find bottlenecks → **X-Ray**.

# AWS Health Dashboard: Service History
- AWS Health Dashboard shows the health of all regions and all the services in them.
- It also shows historical information for each day.
- It has an RSS feed you can subscribe to.

# AWS Health Dashboard: Your Account
- AWS Account Health Dashboard is a global service that provides alerts and remediation guidance when AWS is experiencing events that may impact you.
- AWS Health Dashboard shows how AWS outages directly impact you & your AWS resources and it also gives us alerts, remediation, proactive and scheduled activities.
- We can aggregate data from an entire AWS Organization.

While the Service Health Dashboard displays the general status of AWS services, Account Health Dashboard gives you a personalized view into the performance and availability of the AWS services underlying your AWS resources.

> Exam tip: Status of all AWS services everywhere → **Health Dashboard: Service History**. Events affecting your own resources → **Health Dashboard: Your Account**.

Next Page: [Machine Learning](../Machine%20Learning/Machine-Learning.md)
