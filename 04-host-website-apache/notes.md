# 04: Host a Website with Apache on EC2

**Date:** [2-12-2026]

## Goal

Serve a simple web page from my EC2 instance.

## Steps

1. Opened port 80 (HTTP) in the security group
2. Installed and started Apache:

```bash
sudo dnf install -y httpd
sudo systemctl start httpd
sudo systemctl enable httpd
```

3. Created the page:

```bash
echo "Hello from my first EC2 server!" | sudo tee /var/www/html/index.html
```

4. Opened `http://<public-ip>` in the browser

## Problem I hit

The `echo ... | sudo tee /var/www/html/index.html` command failed at first.

- **Cause:** [e.g. Apache wasn't installed yet so the folder didn't exist / curly quotes from copy-paste]
- **Fix:** i run the command to install the appropriate dependencies.
- **Lesson:** Check that the target folder exists, and type commands by hand if pasted quotes cause trouble.

## What I learned

- Security groups act as a firewall: port 80 must be open for web traffic
- `curl localhost` tests the server from the inside, so I can tell server problems from firewall problems
