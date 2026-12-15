# 12: Amazon Lightsail

**Date:** [15-12-2026]
**Region:** [e.g. eu-west-1]
**Blueprint:** Amazon Linux 2023 (OS only)
**Plan:** [smallest plan, e.g. 512 MB RAM]

## Goal

Launch a simple server on Lightsail, host a web page, and compare the experience with EC2.

## What I did

1. Created an instance named `my-lightsail-server`
2. Connected with the browser-based SSH terminal
3. Tried to install Apache and host a page (see the problem below)
4. [Attached a static IP: yes/no]
5. [Took a snapshot: yes/no]

## Firewall rules (Networking tab)

| Port | Protocol | Why          |
| ---- | -------- | ------------ |
| 22   | SSH      | Remote login |
| 80   | HTTP     | Web page     |

## Problem I hit: `dnf install` was "Killed"

- **What I saw:** After running `sudo dnf install -y httpd`, the terminal printed `Killed`. Then `httpd.service not found` and `/var/www/html: No such file or directory` appeared.
- **Cause:** The smallest plan has very little RAM (512 MB). The install ran out of memory and Linux killed the process, so Apache was never installed. The later errors were just a result of that.
- **Mistake that made it worse:** I pasted several commands at once, so the later commands ran even though the first one failed.
- **Fix:** Created a 1 GB swap file, then retried the install on its own:

```bash
sudo dd if=/dev/zero of=/swapfile bs=1M count=1024
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
free -m
sudo dnf install -y httpd
sudo systemctl start httpd
sudo systemctl enable httpd
echo "Hello from Lightsail!" | sudo tee /var/www/html/index.html
curl localhost
```

- **Result:** [did it work? what did `curl localhost` and the browser show?]
- **Lesson:** Run commands one at a time and read the output before moving on. Check memory with `free -m` on small instances.

## Lightsail vs EC2 (my experience)

|                           | Lightsail                                  | EC2                                           |
| ------------------------- | ------------------------------------------ | --------------------------------------------- |
| Setup                     | [fewer steps, bundle chosen in one screen] | [more choices: AMI, key pair, security group] |
| Pricing                   | Flat monthly price                         | Pay per use                                   |
| Firewall                  | Simple port rules in the Networking tab    | Security groups                               |
| Static IP                 | Built in, free while attached              | Elastic IP                                    |
| Memory on smallest option | [512 MB, caused the install problem]       | [t2.micro has 1 GB]                           |

## Key concepts

- **Blueprint:** the OS or app the instance starts with
- **Plan / bundle:** size and fixed monthly price
- **Static IP:** fixed address that survives restarts
- **Snapshot:** backup of the instance
- **Billing:** an instance bills while it exists, even when stopped

## What I learned

- Lightsail hides much of AWS's complexity, which makes it quick to start
- A small plan can run out of memory during installs, and swap space is a workaround
- A LAMP blueprint would have skipped the Apache install
- [add your own]

## Cleanup

- Deleted the instance (stopping does not stop billing): [yes/no]
- Released the static IP: [yes/no]
- Deleted snapshots: [yes/no]

(Do not commit your public IP, account ID or key files.)
