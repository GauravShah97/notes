# Amazon WorkSpaces
- Amazon WorkSpaces is a managed Desktop as a Service (DaaS) solution to easily provision Windows or Linux desktops.
- Great to eliminate management of on-premises VDI (Virtual Desktop Infrastructure).
- Fast and quickly scalable to thousands of users.
- **Secured data**: integrates with KMS (Key Management Service).
- Pay-as-you-go service with monthly or hourly rates.

# Amazon AppStream 2.0
- Amazon AppStream 2.0 is a Desktop Application Streaming Service.
- Deliver to any computer, without acquiring or provisioning infrastructure.
- The application is delivered from within a web browser.

## Amazon AppStream 2.0 vs WorkSpaces
- **WorkSpaces**:
  - Fully managed VDI and desktop available.
  - The users connect to the VDI and open native or WAM (WorkSpaces Application Manager) applications.
  - WorkSpaces are on-demand or always on.
- **AppStream 2.0**:
  - Stream a desktop application to web browsers (no need to connect to a VDI).
  - Works with any device (that has a web browser).
  - Allows you to configure an instance type per application type (CPU, RAM, GPU).

> Exam tip: A full virtual desktop → **WorkSpaces**. Stream a single application to a web browser → **AppStream 2.0**.

# AWS IoT Core
- AWS IoT Core allows you to easily connect IoT (Internet of Things) devices to the AWS Cloud.
- Serverless, secure & scalable to billions of devices and trillions of messages.
- Your applications can communicate with your devices even when they aren't connected to AWS IoT Core.
- Integrates with a lot of AWS services (Lambda, S3, SageMaker, etc.).
- Build IoT applications that gather, process, analyze, and act on data.

> Exam tip: Connect IoT devices to AWS → **IoT Core**.

# AWS Amplify
- A set of tools and services that helps you develop and deploy scalable full stack web and mobile applications.
- It covers Authentication, Storage, API (REST, GraphQL), CI/CD, PubSub, Analytics, AI/ML Predictions, Monitoring, Source Code from AWS, GitHub, etc.

# AWS AppSync
- AppSync stores and syncs data across mobile and web apps in real-time.
- Makes use of GraphQL (mobile technology from Facebook).
- Client code can be generated automatically.
- Integrations with DynamoDB / Lambda.
- Real-time subscriptions.
- Offline data synchronization (replaces Cognito Sync).
- Fine-grained security.
- AWS Amplify can leverage AWS AppSync in the background!

> Exam tip: A GraphQL API with real-time and offline data sync → **AppSync**. Tools to build and deploy full-stack web and mobile apps → **Amplify**.

# AWS Device Farm
- Fully managed service that tests your web and mobile apps against desktop browsers, real mobile devices, and tablets.
- Run tests concurrently on multiple devices (speed up execution).
- Ability to configure device settings (GPS, language, Wi-Fi, Bluetooth, ...).

> Exam tip: Test apps on real phones, tablets and browsers → **Device Farm**.

# AWS Ground Station
- Fully managed service that lets you control satellite communications, process data, and scale your satellite operations.
- Provides a global network of satellite ground stations near AWS Regions.
- Allows you to download satellite data to your AWS VPC within seconds.
- Send satellite data to S3 or an EC2 instance.
- **Use cases**: weather forecasting, surface imaging, communications, video broadcasts.

> Exam tip: Control satellites, or download satellite data into AWS → **Ground Station**.

# Amazon Pinpoint
- Scalable 2-way (outbound/inbound) marketing communications service.
- Supports email, SMS, push, voice, and in-app messaging.
- Ability to segment and personalize messages with the right content to customers.
- Possibility to receive replies.
- Scales to billions of messages per day.
- **Use cases**: run campaigns by sending marketing, bulk, and transactional SMS messages.
- **Versus Amazon SNS or Amazon SES**:
  - In SNS & SES you manage each message's audience, content, and delivery schedule.
  - In Amazon Pinpoint, you create message templates, delivery schedules, highly targeted segments, and full campaigns.
- **Note**: AWS ended support for Amazon Pinpoint on 30 October 2026 and points customers to AWS End User Messaging and Amazon SES instead. It can still appear in older practice questions.

Next Page: [Disaster Recovery](Disaster-Recovery.md)
