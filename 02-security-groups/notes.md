# 02: Security Groups

**Date:** [2-12-2026]

## Goal

Understand how security groups control traffic to an EC2 instance.

## What I did

1. Opened my instance → Security tab → Inbound rules
2. Reviewed the default SSH rule (port 22)
3. Changed SSH source from `0.0.0.0/0` to **My IP**
4. Added an HTTP rule (port 80) so my website could be reached

## Key terms

| Term          | Meaning                                             |
| ------------- | --------------------------------------------------- |
| Inbound       | Traffic coming into the server                      |
| Outbound      | Traffic leaving the server (all allowed by default) |
| Port 22       | SSH                                                 |
| Port 80 / 443 | HTTP / HTTPS                                        |
| `0.0.0.0/0`   | The whole internet                                  |

## Problems I hit

- [e.g. page didn't load until I added the port 80 rule]

## What I learned

- A security group is a firewall: everything inbound is blocked unless a rule allows it
- Restricting SSH to my own IP reduces the risk of brute-force login attempts
- If my IP changes, I must update the SSH rule or I'll be locked out

## Sceenshots

![Security groups](image.png)
