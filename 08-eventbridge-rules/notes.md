# 08: Amazon EventBridge Rules

**Date:** [6-12-2026]
**Region:** [e.g. eu-west-1]

## Goal

Route AWS events to a target automatically, using a rule that alerts me when my EC2 instance stops.

## What I did

1. Reused my SNS topic `my-first-topic` as the target
2. Created a rule named `ec2-stopped-alert` on the **default** event bus
3. Chose the event pattern below
4. Set the target to my SNS topic
5. Stopped my EC2 instance and waited for the email: [received yes/no, after about how long]

## Event pattern

```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["stopped"]
  }
}
```

## Key concepts

- **Event bus:** the pipeline events flow through (the default bus receives AWS service events)
- **Rule:** matches events by pattern
- **Target:** where matched events are sent (SNS, SQS, Lambda, and more)
- **Scheduler:** runs tasks on a schedule, like a cron job

## Problems I hit

- no email arrived because the rule was on the wrong region or bus
- **Fix:**

## What I learned

- EventBridge reacts to things happening in my AWS account without me polling for them
- A rule only matches events that fit its pattern, so the pattern must be precise
- SQS, SNS and EventBridge work well together: EventBridge detects, SNS fans out, SQS buffers
- [add your own]

## Cleanup

Deleted the rule so I stop getting emails: [yes/no]

## Screenshot

![alt text](event1.png) ![alt text](eventbridge.png)
