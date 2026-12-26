# The AWS subject: card text for index.html, chapter list and index groups. tools/md2html.py reads this.
ORDER = 1
LABEL = "AWS notes"
ICON = "AWS"
TITLE = "AWS Certified Cloud Practitioner"
CODE = "CLF-C02"
BLURB = "Notes for the CLF-C02 exam, from cloud basics to billing and architecture."
NAV_TITLE = "AWS Cloud Practitioner notes"

SECTIONS = [  # label, md folder, html folder, pages (file, title)
    ("Cloud Computing", "Cloud Computing", "cloud-computing", [
        ("Cloud-Computing", "Cloud Computing", "Overview"),
        ("Cloud-Computing-Types", "Cloud Computing Types"),
        ("AWS-Basic-Concepts", "AWS Basic Concepts"),
    ]),
    ("IAM", "IAM", "iam", [
        ("Identity-and-Access-Management", "Identity and Access Management"),
        ("Accessing-AWS", "Accessing AWS"),
    ]),
    ("Elastic Compute Cloud", "Elastic Compute Cloud", "elastic-compute-cloud", [
        ("Amazon-EC2", "Amazon Elastic Compute Cloud"),
        ("EC2-Purchasing-Options", "EC2 Instances Purchasing Options"),
        ("EC2-Security", "Security Groups", "EC2 Security"),
        ("AMI-and-Image-Builder", "Amazon Machine Image (AMI)", "AMI and EC2 Image Builder"),
    ]),
    ("EC2 Instance Storage", "EC2 Instance Storage", "ec2-instance-storage", [
        ("EBS-Volume", "EBS Volume"),
        ("EFS-and-FSx", "EFS and FSx"),
    ]),
    ("ELB and ASG", "ELB and ASG", "elb-and-asg", [
        ("Scalability-and-Elasticity", "Scalability and Elasticity"),
        ("ELB-and-ASG", "Load Balancers and Auto Scaling Groups"),
    ]),
    ("Other Compute Options", "Other Compute Options", "other-compute-options", [
        ("Containers-Batch-and-Lightsail", "Other Compute Options", "Containers, Batch and Lightsail"),
        ("Serverless-Offerings", "Serverless Offerings"),
    ]),
    ("S3", "S3", "s3", [
        ("Amazon-S3", "Amazon S3"),
        ("S3-Security", "Amazon S3 Security", "S3 Security"),
        ("S3-Features", "S3 Features"),
        ("S3-Storage-Classes", "Storage Classes", "S3 Storage Classes"),
    ]),
    ("Databases", "Databases", "databases", [
        ("Databases", "Databases", "Overview"),
        ("Relational-Databases", "Relational Databases"),
        ("NoSQL-Databases", "NoSQL Databases"),
        ("Caching", "Caching"),
        ("Other-Database-Services", "Other Database Services"),
        ("Analytics-Services", "Analytics Services"),
    ]),
    ("VPC and Networking", "VPC and Networking", "vpc-and-networking", [
        ("Networking-Basics", "Networking Basics"),
        ("Route-Tables-NACL-and-Security-Groups", "Route Tables, NACL and Security Groups"),
        ("VPC-Services", "VPC Services"),
        ("Hybrid-Cloud-Connection", "Hybrid Cloud Connection"),
    ]),
    ("Global Infrastructure", "Global Infrastructure", "global-infrastructure", [
        ("AWS-Global-Infrastructure", "AWS Global Infrastructure"),
        ("Global-Applications", "Global Applications"),
        ("Other-Global-Applications", "Other Global Applications"),
    ]),
    ("Deploying and Managing Infrastructure at Scale", "Deploying and Managing Infrastructure at Scale", "deploying-and-managing-infrastructure-at-scale", [
        ("CloudFormation-and-Systems-Manager", "Deploying and Managing Infrastructure at Scale", "CloudFormation and Systems Manager"),
        ("Developer-Services", "Developer Services"),
    ]),
    ("Cloud Integration", "Cloud Integration", "cloud-integration", [
        ("Cloud-Integrations", "Cloud Integrations"),
    ]),
    ("Cloud Monitoring", "Cloud Monitoring", "cloud-monitoring", [
        ("Cloud-Monitoring", "Cloud Monitoring", "Overview"),
        ("CloudWatch-Services", "CloudWatch Services"),
        ("Other-Monitoring-Services", "Other Monitoring Services"),
    ]),
    ("Machine Learning", "Machine Learning", "machine-learning", [
        ("Machine-Learning", "Machine Learning"),
    ]),
    ("Other Services", "Other Services", "other-services", [
        ("Other-Services", "Other Services"),
        ("Disaster-Recovery", "Disaster Recovery Strategies", "Disaster Recovery"),
        ("Cloud-Migration", "Cloud Migration"),
    ]),
    ("Security and Compliance", "Security and Compliance", "security-and-compliance", [
        ("DDoS-Protection-and-Firewalls", "DDoS Protection and Firewalls"),
        ("Encryption-and-Certificates", "Encryption and Certificates"),
        ("Other-Security-Services", "Other Security Services"),
    ]),
    ("Advanced Identity", "Advanced Identity", "advanced-identity", [
        ("Advanced-Identity-Services", "Advanced Identity Services"),
    ]),
    ("Account, Billing and Support", "Account Billing and Support", "account-billing-and-support", [
        ("Account-Management", "Account Management"),
        ("AWS-Pricing-Models", "Pricing Models in AWS"),
        ("Billing-and-Costing", "Billing and Costing"),
        ("Support-Plans", "Support Plans"),
    ]),
    ("AWS Architecting and Ecosystem", "AWS Architecting and Ecosystem", "aws-architecting-and-ecosystem", [
        ("AWS-Architecting", "AWS Architecting"),
        ("AWS-CAF-and-Ecosystem", "AWS CAF and Ecosystem"),
    ]),
    ("Concept Maps", "Concept Maps", "concept-maps", [
        ("Concept-Maps", "Concept Maps"),
    ]),
    ("All Amazon Services", "All Amazon Services", "all-amazon-services", [
        ("All-Amazon-Services", "All Amazon Services"),
    ]),
]
PARTS = {  # index group headings: shown above the section named here, which starts the group
    "Cloud Computing": "Foundations", "Elastic Compute Cloud": "Compute", "S3": "Storage and Databases",
    "VPC and Networking": "Networking and Global Reach", "Deploying and Managing Infrastructure at Scale": "Building and Running Apps",
    "Security and Compliance": "Security", "Account, Billing and Support": "Cost and Architecture", "Concept Maps": "Reference",
}
