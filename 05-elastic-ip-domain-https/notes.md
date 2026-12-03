Step 1: Attach an Elastic IP (fixed address)

Your instance's normal public IP changes every time you stop and start it. An Elastic IP stays the same.

EC2 → left menu → Elastic IPs → Allocate Elastic IP address
Leave the defaults → Allocate
Select the new IP → Actions → Associate Elastic IP address
Resource type: Instance → pick your instance → Associate

Your website is now at http://YOUR_ELASTIC_IP, and the address survives stops and restarts.

Cost warning: AWS now charges a small hourly fee for public IPv4 addresses. The free tier covers 750 hours a month for the first 12 months, but an Elastic IP that isn't attached to a running instance gets billed. When you finish practicing, disassociate and release it:
Elastic IPs → select it → Actions → Release Elastic IP address.

---

Step 2: Point a domain name at it (Route 53)
Search Route 53 → Registered domains → Register domain (a .com costs roughly $13/year, and this is not free)
Route 53 creates a hosted zone for you (about $0.50/month)
Open the hosted zone → Create record
Record type: A
Value: your Elastic IP
Create
Wait a few minutes, then open http://yourdomain.com

If you don't want to spend money yet, skip this step and the HTTPS step. You can practice everything else for free.

---

Step 3: Add HTTPS (free certificate)

This requires a working domain from Step 2. On your instance:

Open port 443 in the security group (type HTTPS, source 0.0.0.0/0)
Install Certbot (Let's Encrypt) and get a certificate:
bash
sudo dnf install -y python3-certbot-apache mod_ssl
sudo certbot --apache -d yourdomain.com
Follow the prompts (email, accept terms)
Open https://yourdomain.com and look for the padlock 🔒

Certbot renews certificates automatically.

## Screenshots

![Elastic IP](image.png)
