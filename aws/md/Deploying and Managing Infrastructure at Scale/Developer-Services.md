# Elastic Beanstalk
- Elastic Beanstalk is an AWS managed, developer-centric view of deploying an application on AWS.
- The developer is responsible just for deploying the application code.
- It uses all the basic components like EC2, ASG, RDS, ELB etc., but it's all in one view that's easy to make sense of while giving us full control over the configuration.
- Platform as a Service (PaaS), limited to certain programming languages or Docker.

## Three Architecture Models
- **Single Instance deployment**: good for dev.
- **LB + ASG**: great for production or pre-production web applications.
- **ASG only**: great for non-web apps in production (workers, etc.).

> Exam tip: Developers only want to upload their code while AWS runs the EC2 instances, ASG and load balancer → **Elastic Beanstalk** (PaaS).

# Elastic Beanstalk: Health Monitoring
- Health agent pushes metrics to CloudWatch.
- Checks for app health and publishes health events.

# AWS CodeDeploy (hybrid)
- AWS CodeDeploy deploys and upgrades any application onto servers.
- It works with EC2 instances as well as on-premises servers, hence a hybrid service.

# CodeCommit
CodeCommit is a fully managed source-control service that hosts Git-based repositories (version controlled).

# CodeBuild
CodeBuild builds and tests code in AWS. It compiles source code, runs tests, and produces packages that are ready to be deployed.

# CodePipeline
- CodePipeline is a fully managed service that orchestrates the different steps to have the code automatically pushed to production (CI/CD).

# CodeArtifact
- CodeArtifact is a secure, scalable, and cost-effective artifact management service for software development.
- Works with common dependency management tools such as Maven, Gradle, npm, yarn, twine, pip, and NuGet.

> Exam tip: Store code in Git → **CodeCommit**. Build and test → **CodeBuild**. Deploy to EC2 or on-premises servers → **CodeDeploy**. Automate the whole CI/CD pipeline → **CodePipeline**. Store software packages and dependencies → **CodeArtifact**.

Next Page: [Cloud Integrations](../Cloud%20Integration/Cloud-Integrations.md)
