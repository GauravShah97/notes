# Security Groups
- Security Groups are the foundation of network security in AWS. They control how traffic is allowed into or out of our EC2 instances.
- Security groups only contain allow rules.
- Security group rules can reference by IP or by security group.

![Security group as a firewall between the internet and an EC2 instance](../../diagrams/sg-firewall.svg)

# Security Group Working
- Security groups act as a "firewall" on EC2 instances.
- They regulate:
  - Access to ports.
  - Authorized IP ranges: IPv4 and IPv6.
  - Inbound network traffic (from other to the instance).
  - Outbound network traffic (from the instance to other).
- All inbound traffic is blocked by default.
- All outbound traffic is authorized by default.

![Security group diagram: port 22 allowed from your computer, blocked from another computer, and outbound open to any IP and port](../../diagrams/sg-diagram.svg)

# Accessing the EC2 instance
- **SSH (Secure Shell)**: one of the most important functions. It allows you to control a remote machine, all using the command line.
- **EC2 Instance Connect**: AWS pushes a temporary public key to the instance for about 60 seconds. It still needs port 22 open, but you manage no key files.
- **Session Manager** (in AWS Systems Manager): needs no port 22 at all. The instance needs an IAM role.
- **Windows instances**: use RDP (Remote Desktop Protocol) on port 3389 instead.

# Security Group Features
- A security group can be attached to multiple instances.
- A security group is locked down to a Region / VPC combination.
- A security group lives "outside" the EC2 instance, i.e., if traffic is blocked, the EC2 instance won't see it.
- It's good to maintain one separate security group for SSH access.
- If your application is not accessible (time out), then it's a security group issue.
- If your application gives a "connection refused" error, then it's an application error or it's not launched.

> Exam tip: Connecting to an instance **times out** → a Security Group problem. **Connection refused** → the application isn't running or is failing.

# Classic Ports to Know
| Port | Protocol | Used for |
|---|---|---|
| **22** | SSH (Secure Shell) | Log into a Linux instance. |
| **21** | FTP (File Transfer Protocol) | Upload files into a file share. |
| **22** | SFTP (Secure File Transfer Protocol) | Upload files using SSH. |
| **80** | HTTP | Access unsecured websites. |
| **443** | HTTPS | Access secured websites. |
| **3389** | RDP (Remote Desktop Protocol) | Log into a Windows instance. |

# Accessing EC2 using SSH
1. **Key pair**: when you launch the instance, you pick or create a key pair. AWS keeps the public key and installs it on the instance. You download the private key (a `.pem` file) once, and AWS never shows it again.
2. **Network path**: the instance needs a public IPv4 address (or you connect from inside the VPC or over a VPN), a route to an internet gateway, and a security group that allows inbound TCP port 22 from your IP.
3. **Key permissions**: SSH refuses a private key that others can read, so run `chmod 400 my-key.pem`.
4. **Connect**: run `ssh -i my-key.pem ec2-user@<public-ip>`. The user name depends on the image: `ec2-user` on Amazon Linux, `ubuntu` on Ubuntu.
5. **Login**: the instance proves its identity with a host key, and your client proves it holds the private key. The private key never leaves your machine, and everything after that is encrypted.

## SSH troubleshooting
- **Time out**: the security group, the route or your IP address is wrong.
- **Permission denied (publickey)**: wrong key, wrong user name or wrong key permissions.
- **Connection refused**: SSH is not running on the instance.

Next Page: [AMI and EC2 Image Builder](AMI-and-Image-Builder.md)
