# 01: Launch My First EC2 Instance

**Date:** [1-12-2026]
**Region:** [e.g. eu-west-1]

## Goal

Launch a virtual server on AWS and connect to it.

## What I did

1. Created an AWS account and logged into the console
2. Opened EC2 → Launch instance
3. Chose: Amazon Linux 2023, t2.micro (free tier), new key pair (.pem), default network settings, 8 GB storage
4. Connected using EC2 Instance Connect (browser terminal)

## Commands I ran

```bash
whoami
cat /etc/os-release
sudo dnf update -y
df -h
```

## Problems I hit

- I did not get hit with any problem at this stage.

## What I learned

- An EC2 instance is a virtual server I rent by the hour
- A key pair is used for SSH access, and the .pem file can only be downloaded once
- Stopping pauses the instance, terminating deletes it

## Cost check

Terminated the instance after practice: [yes/no]

## Screenshots

![create ec2 instance](image.png)

![Instance inbound and outbound rules](image-1.png)
