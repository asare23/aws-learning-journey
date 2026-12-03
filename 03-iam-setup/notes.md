# 03: IAM Setup

**Date:** [2-12-2026]

## Goal

Secure my AWS account and stop using the root user for daily work.

## What I did

1. Enabled MFA on the root account
2. Created an admin IAM user with AdministratorAccess
3. Enabled MFA on the IAM user
4. Created user groups (Admins, Developers, ReadOnly)
5. Set a password policy (12+ characters, mixed character types)
6. Created a role for EC2 to read from S3
7. Enabled CloudTrail for audit logging

## Key concepts

- **User:** a person or app with their own credentials
- **Group:** a collection of users sharing permissions
- **Policy:** a JSON document defining allowed or denied actions
- **Role:** temporary permissions that AWS services can assume, with no passwords
- **Least privilege:** give only the permissions that are needed

## Problems I hit

- [anything that confused you or failed]

## What I learned

- Root is only for billing and emergencies
- Attach permissions to groups, not individual users
- Never hardcode access keys in code or commit them to GitHub
